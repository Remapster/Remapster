// A stand-in for the game: its frame order, a window and a device of its own, and either launcher around the DLL. It tests what
// is unsafe to try in a live client. `standin.exe windower` or `standin.exe ashita`; the DLL is built with the feature `standin`,
// whose test picture is in crates/game/src/standin/core.rs.
#include <windows.h>
#include <d3d8.h>

#include <algorithm>
#include <cmath>
#include <cstdio>
#include <string>
#include <utility>
#include <vector>

#include "Ashita.h"
#include "fake.h"

static int failures = 0;
#define CHECK(c, ...)                                                                                                       \
    do {                                                                                                                    \
        const bool ok_ = (c);                                                                                               \
        failures += !ok_;                                                                                                   \
        printf("%s  ", ok_ ? "pass" : "FAIL");                                                                              \
        printf(__VA_ARGS__);                                                                                                \
        puts("");                                                                                                           \
        fflush(stdout);                                                                                                     \
    } while (0)

// ---- What the game's module has. See fake.cpp ----

using Ashita::FFXI::entity_t, Ashita::FFXI::target_t;
struct Maps { int map; float asked[3]; int calls; bool slow; };
static HMODULE game = LoadLibraryA("FFXiMain.dll");
template <class T> static T in_game(const char* name) { return (T)GetProcAddress(game, name); }
static const auto set_map = in_game<Maps* (*)(int)>("set_map");
static const auto own_index = in_game<short*>("me");
static const auto table = in_game<entity_t**>("table");
static const auto target_object = in_game<target_t**>("target_object");

// ---- The device: the launcher's own in front of Direct3D's ----

static IDirect3DDevice8 *real, *dev;
static struct { void** table; IDirect3DDevice8* real; } front;
static void* front_table[97];
static void* games_present; // as it was before anybody changed the table

// Every method of the device in front puts the real device in place of itself and jumps on.
static void make_front() {
    auto* code = (BYTE*)VirtualAlloc(nullptr, 97 * 32, MEM_COMMIT | MEM_RESERVE, PAGE_EXECUTE_READWRITE);
    for (int i = 0; i < 97; ++i, code += 32) {
        const BYTE body[] = {0x8B, 0x44, 0x24, 0x04, 0x8B, 0x40, 0x04, 0x89, 0x44, 0x24, 0x04, 0x8B, 0x00, 0xFF, 0xA0};
        memcpy(code, body, sizeof body); // eax = this->real; this = eax; eax = its table; jmp [eax + place]
        *(int*)(code + sizeof body) = i * 4;
        front_table[i] = code;
    }
    games_present = front_table[15];
    front = {front_table, real};
    dev = (IDirect3DDevice8*)&front;
}

// ---- Launchers ----

struct State {
    bool visible = true;
    int zone = 245, map = 1;
    float east = 10, north = 20, height = 3, facing = 0; // facing 0 is east and grows clockwise
    bool menu_open = false, typing = false;
};
static State state;
// A packet as the launcher got it from the DLL for the server, or as it gives one. `bytes` keeps what follows it.
using Bytes = std::vector<BYTE>;
static std::vector<std::pair<int, Bytes>> outbox;
struct Jobs { int main = 11, main_level = 40, sub = 9, sub_level = 20; };
static Jobs jobs;
static int jobs_asked = 0;

static bool button = false;
// The left button itself, whoever hears of it.
static void real_button(bool down) {
    button = down;
    mouse_event(down ? MOUSEEVENTF_LEFTDOWN : MOUSEEVENTF_LEFTUP, 0, 0, 0, 0);
}
static void messages() {
    MSG m;
    while (PeekMessageA(&m, nullptr, 0, 0, PM_REMOVE)) TranslateMessage(&m), DispatchMessageA(&m);
}

struct Key { BYTE vk, code; }; // the second is DirectInput's
static const Key M = {'M', DIK_M}, W = {'W', DIK_W}, ESCAPE = {VK_ESCAPE, DIK_ESCAPE}, ALT = {VK_MENU, DIK_LMENU}, CTRL = {VK_CONTROL, DIK_LCONTROL};
enum Turn { Down, Again, Up };
// A key, button or list of keys that the game got in part, or that was changed where it is not ours.
static bool spoiled = false;
static void spoil(bool it_is, int line) {
    if (it_is && !spoiled) printf("      spoiled in line %d\n", line);
    spoiled |= it_is;
}
#define SPOIL(it_is) spoil(it_is, __LINE__)

static bool stopped = false; // the launcher's side does not come any more
struct Launcher {
    HMODULE dll = nullptr;
    std::vector<std::string> chat; // what the DLL said since the last look
    std::vector<std::string> console; // and what it wrote to the launcher's console, or to its log
    virtual const char* path() = 0;
    virtual void load() = 0;
    virtual void unload() = 0;
    virtual void frame() = 0; // the launcher's own work, once per frame
    virtual void command(const char* s) = 0;
    virtual bool mouse_event(int kind, float x, float y, int delta) = 0;
    // Windower's kinds: 0 move, 1 press, 2 release, 3 press of a double click, 4, 5 and 6 the same of the right button, 10 wheel. In back-buffer pixels.
    bool mouse(int kind, float x, float y, int delta = 0) {
        if (kind == 1 || kind == 2 || kind == 3) real_button(kind != 2);
        return mouse_event(kind, x, y, delta);
    }
    // The game gets or sends a packet. True: the DLL wants to keep or change it.
    virtual bool packet(bool sent, int id, Bytes data, bool blocked = false) = 0;
    virtual HRESULT reset(D3DPRESENT_PARAMETERS* pp) = 0;
    template <class F> F get(const char* name) {
        auto f = (F)GetProcAddress(dll, name);
        if (!f) { printf("FAIL  no %s in the DLL\n", name); exit(1); }
        return f;
    }
    void open() {
        dll = LoadLibraryA(path());
        if (!dll) { printf("FAIL  %s does not load: %lu\n", path(), GetLastError()); exit(1); }
    }
    virtual const char* log_path() = 0;
    // Another thread writes it.
    bool logged(const char* what) {
        for (int i = 0; i < 200; ++i, Sleep(10)) {
            std::string all;
            if (FILE* f = fopen(log_path(), "rb")) {
                char part[4096];
                while (size_t n = fread(part, 1, sizeof part, f)) all.append(part, n);
                fclose(f);
            }
            if (all.find(what) != std::string::npos) return !remove(log_path());
        }
        return false;
    }
    bool said(const char* what) {
        bool found = false;
        for (auto& line : chat) found |= line.find(what) != std::string::npos;
        if (!found) for (auto& line : chat) printf("      chat: %s\n", line.c_str());
        chat.clear();
        return found;
    }
};
static Launcher* launcher;
static D3DPRESENT_PARAMETERS pp;
static HWND window;

struct Windower : Launcher {
    FakeLua lua;
    bool settled = false;
    HMODULE core = LoadLibraryA("LuaCore.dll");
    const char* path() override { return "windower\\remapster.dll"; }
    const char* log_path() override { return "windower\\settings\\error.log"; }
    LuaFunction function(const char* name) {
        for (int i = 0; i < lua.count; ++i)
            if (!strcmp(lua.fields[i].name, name)) return lua.fields[i].value.function;
        printf("FAIL  no Lua function %s\n", name);
        exit(1);
    }
    Value call(const char* name, std::vector<Value> arguments = {}) {
        lua.top = 0;
        for (auto& a : arguments) lua.stack[lua.top++] = a;
        return function(name)(&lua) ? lua.stack[lua.top - 1] : Value{};
    }
    static Value number(double n) { Value v; v.kind = Value::Number; v.number = n; return v; }
    static Value text(const char* t) { Value v; v.kind = Value::Text; v.length = strlen(t); strcpy_s(v.text, t); return v; }
    static Value truth(bool b) { Value v; v.kind = Value::Bool; v.number = b; return v; }
    int open_module() { lua.top = lua.count = 0; return get<LuaFunction>("luaopen_remapster")(&lua); }
    void load() override { open(); open_module(); settled = false; }
    void unload() override { call("stop"); lua.count = 0; FreeLibrary(dll); }
    void frame() override {
        if (!lua.count) return;
        if (!settled) settled = call("start").number;
        const State& s = state;
        // Another time than the game's own clock has, so that a test can tell which of them counts.
        call("state", {truth(s.visible), number(s.zone), number(s.map), number(s.east), number(s.north), number(-s.height), number(s.facing), truth(s.menu_open),
                       text("Tester"), number(100), number(2), number(24), number(1), number(7)});
        for (Value v = call("sends"); v.kind == Value::Text; v = call("sends")) outbox.push_back({v.text[0] & 0xFF, Bytes(v.text, v.text + v.length)});
        for (Value v = call("line"); v.kind == Value::Text; v = call("line")) chat.push_back(v.text);
        for (Value v = call("console"); v.kind == Value::Text; v = call("console")) console.push_back(v.text);
    }
    void command(const char* s) override { call("command", {text(s)}); }
    bool packet(bool sent, int id, Bytes data, bool) override {
        Value bytes;
        bytes.kind = Value::Text, bytes.length = data.size();
        memcpy(bytes.text, data.data(), data.size());
        std::vector<Value> all = {truth(sent), number(id), bytes};
        if (sent && id == 0xF4) ++jobs_asked, all.insert(all.end(), {number(jobs.main), number(jobs.main_level), number(jobs.sub), number(jobs.sub_level)});
        return call("packet", all).kind != Value::Nil;
    }
    bool mouse_event(int kind, float x, float y, int delta) override {
        RECT r; // the Lua file makes pixels of the window from Windower's units
        GetClientRect(window, &r);
        return call("mouse", {number(kind), number(x * r.right / pp.BackBufferWidth), number(y * r.bottom / pp.BackBufferHeight), number(delta)}).number;
    }
    std::string opens() { Value v = call("opens"); return {v.text, v.length}; }
    bool closes() { return call("closes").number; }
    // Windower goes through its own device's table.
    HRESULT reset(D3DPRESENT_PARAMETERS* p) override { return dev->Reset(p); }
};

// Which place a virtual method has, from Ashita.h: the compiler's code for a pointer to one is `mov eax, [ecx]; mov eax, [eax + n]`
// and a jump there.
template <class M> static int place(M m) {
    BYTE* p;
    memcpy(&p, &m, 4);
    if (p[0] == 0xE9) p += 5 + *(int*)(p + 1);
    if (p[0] == 0x8B && p[1] == 0x01 && p[2] == 0x8B) {
        if (p[3] == 0x00) return 0;
        if (p[3] == 0x40) return p[4] / 4;
        if (p[3] == 0x80) return *(int*)(p + 4) / 4;
    }
    printf("FAIL  unknown code for a method pointer: %02x %02x %02x %02x\n", p[0], p[1], p[2], p[3]);
    exit(1);
}
static void wrong_method() { puts("FAIL  the plugin called a method that it does not use"); exit(1); }
// An object of Ashita's whose methods are ours where the plugin may call them.
struct Object {
    void** table = methods;
    void* methods[400];
    Object() { std::fill(methods, methods + 400, (void*)wrong_method); }
    // The arguments and results have the types of the header, so a call that does not fit it goes wrong here.
    template <class C, class R, class... A, class F> void set(R (C::*m)(A...) const, F) {
        methods[place(m)] = (void*)&call<F, R, A...>;
    }
    template <class C, class R, class... A, class F> void set(R (C::*m)(A...), F) {
        methods[place(m)] = (void*)&call<F, R, A...>;
    }
    // `__fastcall` with an unused second argument is `__thiscall`.
    template <class F, class R, class... A> static R __fastcall call(void*, void*, A... a) { return (R)F{}(a...); }
};

struct Ashita_ : Launcher {
    Object core, log, properties, chats, input, mice, keyboard, pads, xpads, memory, entity, party, player, target, packets;
    IPlugin* plugin = nullptr;
    mousecallback_f callback = nullptr;
    keyboardcallback_f key_message = nullptr;
    getdevicestatecallback_f key_state = nullptr;
    getdevicedatacallback_f key_changes = nullptr;
    controllercallback_f pad = nullptr;
    xinputcallback_f xpad = nullptr;
    bool no_pads = false; // Ashita has no object for them
    static Ashita_* self;
    static const uint32_t ME = 1024;
    const char* path() override { return "ashita\\plugins\\remapster.dll"; }
    const char* log_path() override { return "ashita\\config\\remapster\\error.log"; }
    Ashita_() {
        self = this;
        core.set(&IAshitaCore::GetProperties, []() { return &self->properties; });
        core.set(&IAshitaCore::GetChatManager, []() { return &self->chats; });
        core.set(&IAshitaCore::GetInputManager, []() { return &self->input; });
        core.set(&IAshitaCore::GetMemoryManager, []() { return &self->memory; });
        core.set(&IAshitaCore::GetPacketManager, []() { return &self->packets; });
        packets.set(&IPacketManager::AddOutgoingPacket, [](uint16_t id, uint32_t size, uint8_t* data) { outbox.push_back({id, Bytes(data, data + size)}); });
        player.set(&IPlayer::GetMainJob, []() { return ++jobs_asked, uint8_t(jobs.main); });
        player.set(&IPlayer::GetMainJobLevel, []() { return uint8_t(jobs.main_level); });
        player.set(&IPlayer::GetSubJob, []() { return uint8_t(jobs.sub); });
        player.set(&IPlayer::GetSubJobLevel, []() { return uint8_t(jobs.sub_level); });
        properties.set(&IProperties::GetFinalFantasyHwnd, []() { return window; });
        log.set(&ILogManager::Log, [](uint32_t level, const char* source, const char* s) {
            CHECK(level == uint32_t(Ashita::LogLevel::Error) && !strcmp(source, "remapster"), "a line of Ashita's log says whose it is");
            self->console.push_back(s);
            return true;
        });
        chats.set(&IChatManager::Write, [](int32_t, bool, const char* s) { self->chat.push_back(s); });
        input.set(&IInputManager::GetMouse, []() { return &self->mice; });
        mice.set(&IMouse::AddCallback, [](const char*, mousecallback_f f) { self->callback = f; });
        mice.set(&IMouse::RemoveCallback, [](const char*) { self->callback = nullptr; });
        input.set(&IInputManager::GetKeyboard, []() { return &self->keyboard; });
        input.set(&IInputManager::GetController, []() { return self->no_pads ? nullptr : &self->pads; });
        input.set(&IInputManager::GetXInput, []() { return &self->xpads; });
        keyboard.set(&IKeyboard::AddCallback, [](const char*, auto& changes, auto& state, auto& message) {
            self->key_changes = changes, self->key_state = state, self->key_message = message;
        });
        keyboard.set(&IKeyboard::RemoveCallback, [](const char*) { self->key_changes = nullptr, self->key_state = nullptr, self->key_message = nullptr; });
        pads.set(&IController::AddCallback, [](const char*, auto& changes, auto& state, auto& button) { self->pad = changes || state ? nullptr : button; });
        pads.set(&IController::RemoveCallback, [](const char*) { self->pad = nullptr; });
        xpads.set(&IXInput::AddCallback, [](const char*, auto& state, auto& button) { self->xpad = state ? nullptr : button; });
        xpads.set(&IXInput::RemoveCallback, [](const char*) { self->xpad = nullptr; });
        chats.set(&IChatManager::IsInputOpen, []() { return uint8_t(state.typing); });
        memory.set(&IMemoryManager::GetTarget, []() { return &self->target; });
        target.set(&ITarget::GetIsMenuOpen, []() { return uint8_t(state.menu_open); });
        memory.set(&IMemoryManager::GetEntity, []() { return &self->entity; });
        memory.set(&IMemoryManager::GetParty, []() { return &self->party; });
        memory.set(&IMemoryManager::GetPlayer, []() { return &self->player; });
        party.set(&IParty::GetMemberTargetIndex, [](uint32_t i) { return i == 0 ? +ME : 0u; });
        party.set(&IParty::GetMemberName, [](uint32_t i) { return i == 0 ? "Tester" : "Somebody"; });
        party.set(&IParty::GetMemberZone, [](uint32_t i) { return uint32_t(i == 0 ? state.zone : 0); });
        player.set(&IPlayer::GetLoginStatus, []() { return uint8_t(2); });
        player.set(&IPlayer::GetIsZoning, []() { return 0u; });
        entity.set(&IEntity::GetActorPointer, [](uint32_t i) { return uintptr_t(i == ME); });
        entity.set(&IEntity::GetStatus, [](uint32_t i) { return i == ME && state.visible ? 0u : 4u; });
        entity.set(&IEntity::GetLocalPositionX, [](uint32_t i) { return i == ME ? state.east : NAN; });
        entity.set(&IEntity::GetLocalPositionY, [](uint32_t i) { return i == ME ? state.north : NAN; });
        entity.set(&IEntity::GetLocalPositionZ, [](uint32_t i) { return i == ME ? -state.height : NAN; });
        entity.set(&IEntity::GetLocalPositionYaw, [](uint32_t i) { return i == ME ? state.facing : NAN; });
    }
    void load() override {
        open();
        CHECK(get<double(__stdcall*)()>("expGetInterfaceVersion")() == ASHITA_INTERFACE_VERSION, "interface version");
        plugin = get<IPlugin*(__stdcall*)(const char*)>("expCreatePlugin")("");
        if (!plugin) return;
        const auto flags = uint32_t(Ashita::PluginFlags::UseCommands | Ashita::PluginFlags::UsePackets | Ashita::PluginFlags::UseDirect3D);
        CHECK(!strcmp(plugin->GetName(), "remapster") && plugin->GetVersion() == 0.7 && plugin->GetFlags() == flags &&
                  plugin->GetInterfaceVersion() == ASHITA_INTERFACE_VERSION && plugin->GetPriority() == 0,
              "the plugin's table fits Ashita.h");
        plugin->Initialize((IAshitaCore*)&core, (ILogManager*)&log, 1);
        plugin->Direct3DInitialize(dev);
    }
    void unload() override {
        auto* p = plugin;
        plugin = nullptr;
        p->Release();
        CHECK(!callback && !key_message && !key_state && !key_changes && !pad && !xpad, "no callback is left after the unload");
        get<void(__stdcall*)(void*)>("expDestroyPlugin")(p);
        FreeLibrary(dll);
    }
    bool packet(bool sent, int id, Bytes data, bool blocked) override {
        const Bytes before = data;
        Bytes modified = data;
        const auto size = uint32_t(data.size());
        const bool kept = sent ? plugin->HandleOutgoingPacket(uint16_t(id), size, data.data(), modified.data(), size, data.data(), false, blocked)
                               : plugin->HandleIncomingPacket(uint16_t(id), size, data.data(), modified.data(), size, data.data(), false, blocked);
        return kept || data != before || modified != before;
    }
    void frame() override {} // its callbacks come from the device below
    void command(const char* s) override {
        CHECK(!plugin->HandleCommand(1, "/rmapper x", false), "leaves other commands alone");
        plugin->HandleCommand(1, (std::string("/rmap ") + s).c_str(), false);
    }
    bool blocked = false; // somebody else keeps the event
    bool mouse_event(int kind, float x, float y, int delta) override {
        RECT r;
        GetClientRect(window, &r);
        const LPARAM at = MAKELPARAM(short(x * r.right / pp.BackBufferWidth), short(y * r.bottom / pp.BackBufferHeight));
        const WPARAM down = button ? MK_LBUTTON : 0;
        if (kind == 10) { // a wheel event has its place on the desktop
            callback(WM_MOUSEMOVE, down, at, false);
            return callback(WM_MOUSEWHEEL, WPARAM(delta) << 16, MAKELPARAM(5000, 5000), false);
        }
        return callback(WM_MOUSEMOVE + kind, down, at, blocked); // Windower's kinds are the numbers of the messages
    }
    // A key as the keyboard sends it, through Windows and a hook as Ashita's. True: the window does not get it.
    bool deaf = false, message_kept = false;
    static LRESULT __stdcall hook(int code, WPARAM w, LPARAM l) {
        if (code == HC_ACTION && !self->deaf && self->key_message && self->key_message(w, l, self->blocked)) return self->message_kept = true;
        return CallNextHookEx(nullptr, code, w, l);
    }
    bool message(Key k, bool down) {
        message_kept = false;
        keybd_event(k.vk, k.code & 0x7F, (down ? 0 : KEYEVENTF_KEYUP) | (k.code >> 7 ? KEYEVENTF_EXTENDEDKEY : 0), 0);
        messages();
        return message_kept;
    }
    // The three ways in which the game gets a key, here in any order. W is held all the time and has to arrive.
    BYTE held[256] = {}; // the keyboard itself
    bool ours_now[256] = {}; // of those, the ones that the game did not get
    int order = 0;
    bool with_alt = false; // M was pressed with Alt, so the window sees its messages in any case
    // True: the game got nothing of it.
    bool key(Key k, Turn t) {
        const DWORD now = GetTickCount(); // the list has the time when it happened, not when the game looks
        held[k.code] = t == Up ? 0 : 0x80;
        if (k.code == M.code && t == Down) with_alt = held[ALT.code];
        const int all = k.code == M.code && with_alt ? 2 : 3;
        int kept = 0;
        for (int n = 0; n < 3; ++n) switch ((order + n) % 3) {
            case 0: {
                const bool got = message(k, t != Up);
                kept += got;
                SPOIL(got && all == 2);
                break;
            }
            case 1: {
                BYTE want[256], keys[256];
                memcpy(want, held, 256);
                want[W.code] = 0x80;
                memcpy(keys, want, 256);
                key_state(nullptr, sizeof keys, keys);
                kept += t == Up || !keys[k.code]; // of a key that is up there is nothing to keep
                for (int c = 0; c < 256; ++c) if (ours_now[c]) want[c] = 0; // the game sees none that it did not get
                keys[k.code] = want[k.code];
                SPOIL(memcmp(keys, want, 256) != 0);
                break;
            }
            case 2: {
                DIDEVICEOBJECTDATA list[3] = {{W.code, 0x80, now, 1}, {k.code, t == Up ? 0ul : 0x80ul, now, 2}, {W.code, 0, now, 3}};
                DWORD count = 3;
                key_changes(nullptr, sizeof *list, list, &count, 0, 3);
                const bool ours = count == 2;
                SPOIL(count < 2 || list[0].dwSequence != 1 || list[count - 1].dwSequence != 3);
                kept += ours;
                break;
            }
        }
        ++order;
        const bool ours = kept == all;
        SPOIL(!ours && kept > (t == Up));
        ours_now[k.code] = ours && t != Up;
        return ours;
    }
    // A change of a gamepad's button. True: the game does not get it.
    bool xinput(int button, int value, bool blocked = false) {
        auto b = uint8_t(button);
        auto v = int16_t(value);
        const bool kept = xpad(&b, &v, blocked, false);
        SPOIL(b != button || v != value);
        return kept;
    }
    bool direct_input(int place, int value) {
        auto p = uint32_t(place);
        int32_t v = value;
        const bool kept = pad(&p, &v, false, false);
        SPOIL(p != place || v != value);
        return kept;
    }
    // Ashita resets Direct3D's device itself, past its own.
    HRESULT reset(D3DPRESENT_PARAMETERS* p) override { return real->Reset(p); }

    // Ashita's device tells the plugin before it calls Direct3D's.
    static bool on_back() {
        IDirect3DSurface8 *a = nullptr, *b = nullptr;
        real->GetBackBuffer(0, D3DBACKBUFFER_TYPE_MONO, &a);
        real->GetRenderTarget(&b);
        if (a) a->Release();
        if (b) b->Release();
        return a == b;
    }
    static HRESULT __stdcall begin(void*) { if (self->plugin) self->plugin->Direct3DBeginScene(on_back()); return real->BeginScene(); }
    static HRESULT __stdcall end(void*) { if (self->plugin) self->plugin->Direct3DEndScene(on_back()); return real->EndScene(); }
    static HRESULT __stdcall present(void*, const RECT* a, const RECT* b, HWND w, const RGNDATA* r) {
        if (self->plugin && !stopped) self->plugin->Direct3DPresent(a, b, w, r);
        return real->Present(a, b, w, r);
    }
    static HRESULT __stdcall draw(void*, D3DPRIMITIVETYPE t, UINT s, UINT n) {
        return self->plugin && self->plugin->Direct3DDrawPrimitive(t, s, n) ? D3D_OK : real->DrawPrimitive(t, s, n);
    }
    static HRESULT __stdcall draw_up(void*, D3DPRIMITIVETYPE t, UINT n, const void* v, UINT s) {
        return self->plugin && self->plugin->Direct3DDrawPrimitiveUP(t, n, v, s) ? D3D_OK : real->DrawPrimitiveUP(t, n, v, s);
    }
    void wrap() {
        front_table[34] = (void*)begin;
        front_table[35] = (void*)end;
        front_table[15] = (void*)present;
        front_table[70] = (void*)draw;
        front_table[72] = (void*)draw_up;
    }
};
Ashita_* Ashita_::self;

// ---- The game ----

static int textures = 0; // how many were made
static HRESULT __stdcall create_texture(void*, UINT w, UINT h, UINT levels, DWORD usage, D3DFORMAT f, D3DPOOL pool, IDirect3DTexture8** to) {
    ++textures;
    return real->CreateTexture(w, h, levels, usage, f, pool, to);
}

static const DWORD WORLD = 0x002040;
static IDirect3DSurface8 *back, *off, *interface_picture;
static IDirect3DTexture8* off_texture;
static IDirect3DVertexBuffer8* menu;
struct V { float x, y, z, w; DWORD c; float u, v; };
static const DWORD FVF = D3DFVF_XYZRHW | D3DFVF_DIFFUSE | D3DFVF_TEX1;

static void make(bool there) {
    if (there) {
        dev->GetBackBuffer(0, D3DBACKBUFFER_TYPE_MONO, &back);
        dev->CreateTexture(1024, 1024, 1, D3DUSAGE_RENDERTARGET, D3DFMT_A8R8G8B8, D3DPOOL_DEFAULT, &off_texture);
        off_texture->GetSurfaceLevel(0, &off);
        dev->CreateRenderTarget(320, 240, D3DFMT_A8R8G8B8, D3DMULTISAMPLE_NONE, FALSE, &interface_picture);
        dev->CreateVertexBuffer(4 * sizeof(V), 0, FVF, D3DPOOL_MANAGED, &menu);
        BYTE* p;
        menu->Lock(0, 0, &p, 0);
        const float l = 180, t = 100, r = 200, b = 280; // over the middle of the map
        const V v[4] = {{l, t, 0, 1, 0x80FF0000}, {r, t, 0, 1, 0x80FF0000}, {l, b, 0, 1, 0x80FF0000}, {r, b, 0, 1, 0x80FF0000}};
        memcpy(p, v, sizeof v);
        menu->Unlock();
    } else {
        menu->Release();
        interface_picture->Release();
        off->Release();
        off_texture->Release();
        back->Release();
    }
}

static std::string states() {
    std::string s;
    char b[64];
    DWORD v;
    auto add = [&](const char* format, auto x) { sprintf_s(b, format, x); s += b; };
    for (int i = 1; i <= 171; ++i) if (SUCCEEDED(dev->GetRenderState(D3DRENDERSTATETYPE(i), &v))) add("%lx,", v);
    for (int stage = 0; stage < 4; ++stage) {
        for (int i = 1; i <= 28; ++i) if (SUCCEEDED(dev->GetTextureStageState(stage, D3DTEXTURESTAGESTATETYPE(i), &v))) add("%lx,", v);
        IDirect3DBaseTexture8* t = nullptr;
        dev->GetTexture(stage, &t);
        add("%p,", t);
        if (t) t->Release();
    }
    D3DVIEWPORT8 p;
    dev->GetViewport(&p);
    add("%lu ", p.X), add("%lu ", p.Y), add("%lu ", p.Width), add("%lu ", p.Height), add("%g ", p.MinZ), add("%g ", p.MaxZ);
    IDirect3DSurface8 *r = nullptr, *z = nullptr;
    dev->GetRenderTarget(&r), dev->GetDepthStencilSurface(&z);
    add("%p ", r), add("%p ", z);
    if (r) r->Release();
    if (z) z->Release();
    IDirect3DVertexBuffer8* stream = nullptr;
    UINT stride = 0;
    dev->GetStreamSource(0, &stream, &stride), add("%p ", stream), add("%u ", stride);
    if (stream) stream->Release();
    dev->GetVertexShader(&v), add("%lx ", v);
    dev->GetPixelShader(&v), add("%lx ", v);
    return s;
}

static std::vector<DWORD> picture;
static DWORD at(int x, int y) { return picture[y * pp.BackBufferWidth + x] & 0xFFFFFF; }
static bool same_states = true, interface_there = true, scaled = false;
static D3DMATRIX camera; // the game's own, while it draws the world
static D3DMATRIX lens; // and what it makes a picture of: 45 degrees to each side with a 1

// A camera that looks this way, 0 is north and growing clockwise, and a little down: x is east, y is down, z is north.
static void look(float to) {
    const float s = sinf(to), c = cosf(to), sd = sinf(0.3f), cd = cosf(0.3f);
    camera = {{{c, s * sd, -s * cd, 0, 0, -cd, -sd, 0, -s, c * sd, -c * cd, 0, 5, 6, 7, 1}}};
}

// One frame in the game's order: the world to a texture, a copy of it to the back buffer in the middle of a scene, then the
// interface. The states before the interface's first draw call are right for the interface alone: each would spoil the map, and
// the map must not change any. A `scaled` interface is drawn to a picture of its own first, which goes to the back buffer in one
// draw call.
static short* compass_x = nullptr; // where the game's compass is, if that can be read
static short drawn_at = 0; // and where it was when the game drew its interface
static float cursor[2]; // the middle of the game's mouse cursor on the screen, none at 0
// Four corners as the game has them for its cursor: one of the pictures of its pointer, turned by 45 degrees. Its red is 0x40.
static void draw_cursor(float scale) {
    const float x = cursor[0] / scale + 2, y = cursor[1] / scale + 9;
    const V v[4] = {{x, y, 0, 1, 0x80400000, 0, 0.34375f}, {x - 11, y - 11, 0, 1, 0x80400000, 0.5f, 0.34375f},
                    {x + 7, y - 7, 0, 1, 0x80400000, 0, 0.65625f}, {x - 4, y - 18, 0, 1, 0x80400000, 0.5f, 0.65625f}};
    dev->DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, v, sizeof(V));
}
// The same picture lies level in the game's menus. This one comes after the cursor.
static void draw_pointer() {
    const V v[4] = {{182, 120, 0, 1, 0x80200000, 0, 0.34375f}, {198, 120, 0, 1, 0x80200000, 0.5f, 0.34375f},
                    {182, 130, 0, 1, 0x80200000, 0, 0.65625f}, {198, 130, 0, 1, 0x80200000, 0.5f, 0.65625f}};
    dev->DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, v, sizeof(V));
}
static HRESULT frame() {
    if (!stopped) launcher->frame();
    IDirect3DSurface8* z;
    dev->GetDepthStencilSurface(&z);
    dev->SetRenderTarget(off, nullptr);
    dev->BeginScene();
    dev->Clear(0, nullptr, D3DCLEAR_TARGET, 0xFF000000 | WORLD, 1, 0);
    dev->SetTransform(D3DTS_VIEW, &camera);
    dev->SetTransform(D3DTS_PROJECTION, &lens);
    dev->EndScene();
    dev->BeginScene();
    dev->SetRenderTarget(back, z);
    if (z) z->Release();

    dev->SetVertexShader(FVF);
    for (auto [s, v] : {std::pair{D3DRS_ZENABLE, 0ul}, {D3DRS_LIGHTING, 0}, {D3DRS_CULLMODE, D3DCULL_NONE}, {D3DRS_ALPHABLENDENABLE, 0},
                        {D3DRS_ALPHATESTENABLE, 0}, {D3DRS_WRAP0, 0}, {D3DRS_COLORWRITEENABLE, 15}})
        dev->SetRenderState(s, v);
    dev->SetTexture(0, off_texture);
    dev->SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG1);
    const float w = float(pp.BackBufferWidth), h = float(pp.BackBufferHeight);
    const V copy[4] = {{0, 0, 0, 1, ~0u, 0, 0}, {w, 0, 0, 1, ~0u, 1, 0}, {0, h, 0, 1, ~0u, 0, 1}, {w, h, 0, 1, ~0u, 1, 1}};
    dev->DrawPrimitiveUP(D3DPT_TRIANGLESTRIP, 2, copy, sizeof(V));

    for (auto [s, v] : {std::pair{D3DRS_ALPHABLENDENABLE, 1ul}, {D3DRS_SRCBLEND, D3DBLEND_ONE}, {D3DRS_DESTBLEND, D3DBLEND_ZERO},
                        {D3DRS_ALPHATESTENABLE, 1}, {D3DRS_ALPHAFUNC, D3DCMP_NOTEQUAL}, {D3DRS_ALPHAREF, 255}, {D3DRS_BLENDOP, D3DBLENDOP_SUBTRACT}, {D3DRS_WRAP0, 3}, {D3DRS_WRAP1, 3},
                        {D3DRS_SPECULARENABLE, 1}, {D3DRS_COLORWRITEENABLE, D3DCOLORWRITEENABLE_RED}, {D3DRS_TEXTUREFACTOR, 0x12345678}})
        dev->SetRenderState(s, v);
    dev->SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2);
    dev->SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE);
    dev->SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2);
    dev->SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE);
    dev->SetTextureStageState(0, D3DTSS_ADDRESSU, D3DTADDRESS_MIRROR);
    dev->SetTextureStageState(1, D3DTSS_TEXCOORDINDEX, 0);
    dev->SetTextureStageState(1, D3DTSS_MIPFILTER, D3DTEXF_LINEAR);
    dev->SetTextureStageState(2, D3DTSS_COLOROP, D3DTOP_SELECTARG1);
    dev->SetTextureStageState(2, D3DTSS_COLORARG1, D3DTA_TFACTOR);
    dev->SetTexture(1, off_texture);
    if (scaled) {
        dev->SetRenderTarget(interface_picture, nullptr);
        if (cursor[0]) draw_cursor(pp.BackBufferWidth / 320.f);
        dev->SetRenderTarget(back, nullptr);
    }
    const D3DVIEWPORT8 menus = {180, 100, 20, 180, 0, 1};
    dev->SetViewport(&menus);
    dev->SetStreamSource(0, menu, sizeof(V));
    const std::string before = states();
    if (interface_there) dev->DrawPrimitive(D3DPT_TRIANGLESTRIP, 0, 2);
    if (compass_x) drawn_at = *compass_x;
    if (cursor[0]) {
        if (!scaled) draw_cursor(1);
        draw_pointer();
        dev->SetStreamSource(0, menu, sizeof(V)); // Direct3D takes it away for vertices from memory
    }
    same_states &= before == states();
    dev->EndScene();
    same_states &= before == states();

    IDirect3DSurface8* image;
    dev->CreateImageSurface(pp.BackBufferWidth, pp.BackBufferHeight, pp.BackBufferFormat, &image);
    dev->CopyRects(back, nullptr, 0, image, nullptr);
    D3DLOCKED_RECT r;
    image->LockRect(&r, nullptr, D3DLOCK_READONLY);
    picture.resize(pp.BackBufferWidth * pp.BackBufferHeight);
    for (UINT y = 0; y < pp.BackBufferHeight; ++y) memcpy(&picture[y * pp.BackBufferWidth], (BYTE*)r.pBits + y * r.Pitch, pp.BackBufferWidth * 4);
    image->UnlockRect();
    image->Release();
    const HRESULT hr = dev->Present(nullptr, nullptr, nullptr, nullptr);
    messages();
    return hr;
}

static HRESULT reset(int w, int h) {
    make(false);
    pp.BackBufferWidth = w, pp.BackBufferHeight = h;
    const HRESULT hr = launcher->reset(&pp);
    if (SUCCEEDED(hr)) make(true);
    return hr;
}

// ---- The tests ----

// The menu writes only red, and the map is dark at this place.
static bool menu_over_map() { return at(190, 190) >> 16 == 0xFF; }
static bool map_there() { return at(230, 190) != WORLD; }
// Tiles come from another thread, so the picture may take a few frames.
template <class F> static bool soon(F f) {
    for (int i = 0; i < 300; ++i) {
        if (frame() != D3D_OK) return false;
        if (f()) return true;
        Sleep(5);
    }
    return false;
}
static bool map_comes() { return soon(map_there); }
static bool map_gone(int frames = 3) {
    bool ok = true;
    for (int i = 0; i < frames; ++i) ok &= frame() == D3D_OK;
    return ok && !map_there();
}
static bool near_to(DWORD a, DWORD b) {
    for (int s = 0; s < 24; s += 8) if (abs(int(a >> s & 255) - int(b >> s & 255)) > 2) return false;
    return true;
}

static void(__stdcall* ask_panic)(UINT, UINT);
static bool(__stdcall* panicked)();
static UINT(__stdcall* damage)(UINT);
static UINT(__stdcall* threads)();
static UINT(__stdcall* allocations)();
static void(__stdcall* snapshot)(float*);
static UINT(__stdcall* frames)();
static void(__stdcall* get_me)(char*);
static void(__stdcall* action)(char*);
struct Row { int index, kind, group, map; float east, north, height; char name[24]; };
struct List { UINT number, zone, count; };
static void(__stdcall* get_crowd)(Row*, List*);
struct Stands { char door[4]; UINT free; };
static UINT(__stdcall* get_moving)(Stands*, UINT*);
struct Lift { char door[4]; float height; int way; };
static UINT(__stdcall* get_lifts)(Lift*);
struct Ship { float east, north, up, heading; };
static UINT(__stdcall* get_ships)(Ship*);
static UINT(__stdcall* get_heard)(char*);
static float(__stdcall* scanned)();
static void(__stdcall* get_names)(char (*)[24]);
static void(__stdcall* order)(UINT, UINT);
static void(__stdcall* get_typed)(char*);
static UINT(__stdcall* can_hide)();
static UINT(__stdcall* window_type)();
static int(__stdcall* game_file)(const char*, char*, UINT);
static void load() {
    launcher->load();
    ask_panic = launcher->get<decltype(ask_panic)>("standin_panic");
    panicked = launcher->get<decltype(panicked)>("standin_panicked");
    damage = launcher->get<decltype(damage)>("standin_damage");
    threads = launcher->get<decltype(threads)>("standin_threads");
    allocations = launcher->get<decltype(allocations)>("standin_allocations");
    snapshot = launcher->get<decltype(snapshot)>("standin_snapshot");
    frames = launcher->get<decltype(frames)>("standin_frames");
    get_me = launcher->get<decltype(get_me)>("standin_me");
    action = launcher->get<decltype(action)>("standin_action");
    get_crowd = launcher->get<decltype(get_crowd)>("standin_crowd");
    get_moving = launcher->get<decltype(get_moving)>("standin_moving");
    get_lifts = launcher->get<decltype(get_lifts)>("standin_lifts");
    get_ships = launcher->get<decltype(get_ships)>("standin_ships");
    get_heard = launcher->get<decltype(get_heard)>("standin_heard");
    scanned = launcher->get<decltype(scanned)>("standin_scanned");
    get_names = launcher->get<decltype(get_names)>("standin_names");
    order = launcher->get<decltype(order)>("standin_order");
    get_typed = launcher->get<decltype(get_typed)>("standin_typed");
    can_hide = launcher->get<decltype(can_hide)>("standin_can_hide");
    window_type = launcher->get<decltype(window_type)>("standin_window");
    game_file = launcher->get<decltype(game_file)>("standin_game_file");
}

static void test_picture() {
    CHECK(map_comes(), "the map comes up");
    launcher->command("rotate"); // north is up, nothing new is drawn
    state.facing = -3.14159265f / 2;
    frame(), frame(), frame();
    // The middle of a square in each quarter: the four tiles lie where they belong, with their own colours.
    CHECK(near_to(at(132, 132), 0xE8D8B0) && near_to(at(262, 132), 0xDCC89A) && near_to(at(132, 262), 0xD0E0B0) && near_to(at(262, 262), 0xB0D0E0),
          "four tiles in place: %06lx %06lx %06lx %06lx", at(132, 132), at(262, 132), at(132, 262), at(262, 262));
    CHECK(at(63, 63) == WORLD && at(316, 316) == WORLD, "the mask cuts the corners: %06lx", at(63, 63));
    CHECK(at(399, 80) == WORLD && at(400, 80) == 0xFFFFFF && at(463, 80) == 0xFFFFFF && at(464, 80) == WORLD && at(420, 59) == WORLD &&
              at(420, 60) == 0xFFFFFF && at(420, 123) == 0xFFFFFF && at(420, 124) == WORLD,
          "a square covers exactly its pixels");
    CHECK(at(409, 80) == 0xFFFFFF && at(410, 80) == 0 && at(411, 80) == 0xFFFFFF && at(420, 109) == 0xFFFFFF && at(420, 110) == 0 && at(420, 111) == 0xFFFFFF,
          "a line one pixel wide stays sharp: %06lx %06lx %06lx", at(409, 80), at(410, 80), at(411, 80));
    CHECK(menu_over_map(), "the menu lies over the map: %06lx", at(190, 190));
    launcher->command("top");
    frame(), frame();
    CHECK(!menu_over_map() && map_there(), "on top: the map lies over the menu");
    launcher->command("under");
    frame(), frame();
    CHECK(menu_over_map() && map_there(), "and under it again");
    scaled = true;
    frame(), frame();
    CHECK(menu_over_map() && map_there(), "a scaled interface lies over the map too");
    scaled = false;
    interface_there = false;
    frame(), frame();
    CHECK(map_there(), "no interface in the frame: the map is drawn at the end of the scene");
    interface_there = true;
    launcher->command("hide");
    CHECK(map_gone(), "hidden by command");
    launcher->command("show");
    CHECK(map_comes(), "shown by command");
    state.visible = false;
    CHECK(map_gone(), "hidden in a cutscene");
    state.visible = true;
    CHECK(map_comes(), "and back after it");
}

// What belongs over the interface, and where the camera looks. The green square lies on the menu, the rest of the map under it.
static bool whole_frames(int n);
static bool over_menu() { return at(190, 206) == 0x00FF00; }
static void test_compass() {
    float s[21];
    snapshot(s);
    CHECK(s[16] == -9, "nobody asks for the camera while nothing needs it");
    look(0.5f);
    launcher->command("compass");
    CHECK(whole_frames(3) && over_menu() && menu_over_map(), "one part lies over the interface and the rest under it: %06lx %06lx", at(190, 206), at(190, 190));
    snapshot(s);
    CHECK(fabsf(s[16] - 0.5f) < 1e-4f, "the camera looks to %g", s[16]);
    bool right = true;
    for (float to = -3; to < 3.1f; to += 0.5f) look(to), right &= whole_frames(1), snapshot(s), right &= fabsf(s[16] - to) < 1e-4f;
    CHECK(right && s[20] == -9, "the camera turns, and each frame knows it, but not how much a camera without a lens sees");
    // Without a tilt it would see 45 degrees to each side. It is where the world is moved back by, along its own three sides.
    lens = {{{1, 0, 0, 0, 0, 1.5f, 0, 0, 0, 0, -1, -1, 0, 0, -1, 0}}};
    look(0);
    const float east = -5, down = 6 * cosf(0.3f) + 7 * sinf(0.3f), north = -6 * sinf(0.3f) + 7 * cosf(0.3f);
    CHECK(whole_frames(2) && (snapshot(s), fabsf(s[17] - east) < 1e-3f && fabsf(s[18] - north) < 1e-3f && fabsf(fabsf(s[19]) - down) < 1e-3f),
          "the camera is at east %g, north %g, height %g", s[17], s[18], s[19]);
    CHECK(fabsf(s[20] - atanf(1 / cosf(0.3f))) < 1e-3f, "and sees %g to each side", s[20]);
    look(3);
    CHECK(whole_frames(1), "it turns once more");
    camera = {};
    CHECK(whole_frames(2) && (snapshot(s), fabsf(s[16] - 3) < 1e-4f && s[20] == -9), "without one the last direction counts, and it sees nothing: %g", s[16]);
    look(1);
    launcher->command("top");
    CHECK(whole_frames(3) && over_menu() && !menu_over_map(), "on top: both lie over the interface");
    launcher->command("under");
    scaled = true;
    CHECK(whole_frames(3) && over_menu() && menu_over_map(), "over a scaled interface too");
    scaled = false, interface_there = false;
    CHECK(whole_frames(3) && over_menu() && map_there(), "without an interface all of it is there");
    interface_there = true;
    launcher->command("full");
    CHECK(soon([] { return at(450, 450) != WORLD; }), "the full map is there");
    launcher->command("full");
    CHECK(soon([] { return at(450, 450) == WORLD; }) && whole_frames(1) && over_menu(), "and gone, and the square is back");
    for (UINT way = 1; way <= damage(0); ++way) {
        damage(way);
        CHECK(frame() == D3D_OK && map_comes() && whole_frames(1) && over_menu(), "damage %u with two parts: the next frame is good", way);
    }
    launcher->command("compass");
    CHECK(whole_frames(3) && !over_menu() && menu_over_map() && map_there(), "off: only the map");
}

// The game's mouse cursor lies over all of ours, once and with the game's own states, and nothing else of the game comes along.
static bool cursor_there() { return at(int(cursor[0]), int(cursor[1])) >> 16 == 0x40; }
static bool pointer_there() { return at(190, 125) >> 16 == 0x20; }
static void test_cursor() {
    cursor[0] = 190, cursor[1] = 240;
    CHECK(whole_frames(3) && cursor_there() && pointer_there() && menu_over_map(), "the map is under it: the game draws its cursor");
    launcher->command("top");
    CHECK(whole_frames(3) && cursor_there() && !menu_over_map() && !pointer_there(), "on top: the cursor alone lies over the map: %06lx", at(190, 240));
    cursor[0] = 250;
    CHECK(whole_frames(1) && cursor_there() && at(190, 240) >> 16 != 0x40, "it moves, and is there once");
    scaled = true;
    CHECK(whole_frames(1) && cursor_there(), "the interface has a size of its own: the cursor is where it belongs: %06lx", at(250, 240));
    scaled = false;
    launcher->command("under"), launcher->command("compass");
    cursor[0] = 190, cursor[1] = 206;
    CHECK(whole_frames(3) && at(190, 206) == 0x40FF00 && menu_over_map() && pointer_there(), "over a part that lies over the interface: %06lx", at(190, 206));
    launcher->command("compass"), launcher->command("full");
    cursor[0] = 450, cursor[1] = 450;
    CHECK(soon([] { return at(430, 430) != WORLD; }) && whole_frames(1) && cursor_there(), "over the full map");
    const HRESULT hr = reset(1024, 768);
    CHECK(SUCCEEDED(hr) && soon([] { return at(430, 430) != WORLD; }) && whole_frames(1) && cursor_there(), "reset while we have it: %08lx", hr);
    reset(800, 600);
    launcher->command("full");
    CHECK(soon([] { return at(430, 430) == WORLD; }), "the full map is gone");
    cursor[0] = 0;
    CHECK(map_comes() && whole_frames(3), "no cursor: all is as before");
}

static void test_state() {
    state = {true, 111, 7, 1.5f, -2.5f, 8.25f, 0.25f};
    frame(), frame();
    float s[21];
    snapshot(s);
    CHECK(s[0] == 1 && s[1] == 111 && s[3] == 1.5f && s[4] == -2.5f && s[5] == 8.25f && fabsf(s[6] - 0.25f - 1.5707964f) < 1e-5f,
          "zone %g, east %g, north %g, height %g, heading %g", s[1], s[3], s[4], s[5], s[6]);
    char me[24];
    get_me(me);
    CHECK(!strcmp(me, "Tester"), "the character is known: %s", me);
    CHECK(s[14] == 7, "weather %g", s[14]);
    state = {};
    state.facing = -3.14159265f / 2;
}

static void test_mouse() {
    CHECK(!launcher->mouse(1, 600, 400) && !launcher->mouse(2, 600, 400), "a click elsewhere is the game's");
    CHECK(launcher->mouse(1, 402, 62) && !launcher->mouse(0, 438, 97) && launcher->mouse(2, 438, 97), "a click on the button is ours");
    frame(), frame(), frame();
    CHECK(at(420, 80) == 0xFF0000, "and does something: %06lx", at(420, 80));
    launcher->command("out");
    frame(), frame(), frame();
    SetWindowPos(window, nullptr, 0, 0, 700, 640, SWP_NOMOVE | SWP_NOZORDER);
    CHECK(launcher->mouse(1, 402, 62) && launcher->mouse(2, 438, 97) && !launcher->mouse(1, 600, 400) && !launcher->mouse(2, 600, 400), "also after the window changed its size");
    SetWindowPos(window, nullptr, 0, 0, 1000, 700, SWP_NOMOVE | SWP_NOZORDER);
    CHECK(launcher->mouse(10, 420, 80, 120) && !launcher->mouse(10, 600, 400, 120), "the wheel is ours on the button, the game's elsewhere");
    frame(), frame(), frame();
    CHECK(at(420, 80) == 0xFF0000, "the wheel does something");
    CHECK(launcher->mouse(1, 402, 62) && launcher->mouse(2, 402, 62) && launcher->mouse(3, 402, 62) && launcher->mouse(2, 402, 62),
          "both presses of a double click are ours");
}

static void test_quiet_frames() {
    for (int i = 0; i < 30; ++i) frame();
    const UINT before = allocations();
    for (int i = 0; i < 100; ++i) launcher->mouse(0, 230 + i, 300), frame();
    CHECK(allocations() == before, "100 quiet frames allocate nothing: %u", allocations() - before);
}

// What the core was asked for last, once this frame is over.
static bool asked(const char* want) {
    char a[100];
    frame();
    action(a);
    const bool ok = !strncmp(a, want, strlen(want));
    if (!ok) printf("      %s, not %s\n", a, want);
    return ok;
}

static void test_commands() {
    for (auto [word, want] : {std::pair{"full", "ToggleFull"}, {"pin", "TogglePin"}, {"pin", "TogglePin"}, {"full", "ToggleFull"},
                              {"close", "CloseFull"}, {"center", "Centre"}, {"centre", "Centre"}, {"back", "Back"}, {"lock", "ToggleLock"}, {"lock", "ToggleLock"}}) {
        launcher->command(word);
        CHECK(asked(want), "command %s", word);
    }
    for (auto [line, want] : {std::pair{"layer monsters", "ToggleLayer(Minimap, Monsters)"}, {"watch Goblin Bounty Hunter", "Watch(Name([71, 111, 98, 108, 105, 110, 32, 66"},
                              {"unwatch", "Watch(Name([0, 0"}}) {
        launcher->command(line);
        CHECK(asked(want), "command %s", line);
    }
    launcher->command("full"), soon([] { return at(450, 450) == 0x2060A0; });
    launcher->command("layer npcs");
    CHECK(asked("ToggleLayer(Full, Npcs)"), "a layer of the full map while it is open");
    launcher->command("full"), frame(), frame(), frame();
    launcher->chat.clear();
    launcher->command("");
    frame(), frame();
    CHECK(launcher->said("rmap: settings, edit, full"), "help");
    launcher->command("version");
    frame();
    CHECK(launcher->said(launcher == Ashita_::self ? "built by hand, for Ashita v4" : "built by hand, for Windower 4"), "version");
    launcher->command("stats");
    frame();
    CHECK(launcher->said(" handles."), "stats");
}

// ---- Characters ----

static const short ME = 1024;
static BYTE actors[0x900][0x100]; // what the game draws for each, of which the DLL reads two bytes
static entity_t characters[0x900];
static target_t target;
static List list; // the last one that the core got

// A character that the game shows, 5 yalms away. `spawn` as in the client: 1 a player, 2 an NPC, 0x10 a monster.
static entity_t& add(int index, const char* name, UINT spawn = 0x10) {
    entity_t& e = characters[index] = {};
    e.TargetIndex = index, e.ServerId = 0x1000000 + index;
    strcpy_s((char*)e.Name, sizeof e.Name, name);
    memset(actors[index], 0, sizeof actors[index]);
    e.ActorPointer = (uintptr_t)actors[index];
    e.Movement.LocalPosition = {13, -3, 24}; // east, down, north
    e.Distance = 25;
    e.Type = spawn & 1 ? 0 : 2, e.Look.Hair = 0x100;
    e.Render.Flags0 = 0x200;
    e.SpawnFlags = spawn;
    table[index] = &e;
    return e;
}

static std::vector<Row> crowd() {
    static Row rows[300];
    get_crowd(rows, &list);
    return {rows, rows + min(list.count, 300)};
}
// The next list, which comes within a quarter of a second.
static std::vector<Row> next_list() {
    crowd();
    const UINT before = list.number;
    soon([&] { return crowd(), list.number != before; });
    return crowd();
}
static const Row* find(const std::vector<Row>& all, int index) {
    for (auto& r : all) if (r.index == index) return &r;
    return nullptr;
}

// The player, one of each kind, and all who must not come through.
static const int SHOWN = 7;
static void add_people() {
    *own_index = ME;
    add(ME, "Myself", 0xD);
    characters[ME].PetTargetIndex = 1800;
    characters[ME].Distance = 0;
    add(1, "Goblin Bounty Hunter").Movement.LocalPosition = {-1.5f, -8.25f, 2.5f};
    add(2, "Shopkeeper", 2);
    add(1025, "Friend", 0xD);
    add(1026, "Stranger", 1);
    add(1027, "Ally", 9);
    add(2303, "Trust", 0xE);

    add(20, "hidden by the server").Render.Flags0 |= 0x4000;
    add(21, "too far").Distance = 2500;
    add(22, "");
    memset(add(23, "").Name, 'x', 28);
    table[24] = nullptr;
    add(25, "no model").ActorPointer = 0;
    add(26, "model hidden 1"), actors[26][0xB2] = 0x80;
    add(27, "model hidden 2"), actors[27][0xB3] = 1;
    add(28, "a door").Type = 3;
    add(29, "dead").Status = 3;
    add(30, "Invisible", 1).Render.Flags2 |= 0x40;
    add(31, "no target").Render.Flags2 |= 0x10;
    add(32, "out of date").Render.Flags1 |= 0x1000;
    add(33, "name hidden").Render.Flags4 |= 0x80;
    add(34, "not in the world").Render.Flags0 = 0;
    add(35, "monstrosity", 1).MonstrosityFlag = 1;
    add(36, "nowhere").Movement.LocalPosition.Y = NAN;
    add(37, "a thing").Look.Hair = 0x32;
    add(38, "not ready", 0);
    add(39, "no number").ServerId = 0;
    add(1800, "Carbuncle", 0x102); // the player's own
}
static void clear_people() { std::fill(table, table + 0x900, nullptr), *own_index = 0, *target_object = nullptr; }

// Windower's own map can be that of somebody else, and its phase of the moon is not the game's. So the game itself is asked, on the thread
// that draws.
static void test_map_and_time() {
    const State before = state;
    *own_index = ME;
    add(ME, "Myself", 0xD).Distance = 0;
    state = {true, 111, 5, 1.5f, -2.5f, 8.25f};
    const float* asked = set_map(7)->asked;
    float s[21];
    frame(), frame();
    snapshot(s);
    CHECK(s[2] == 7, "the game says which map it is, not its launcher: %g", s[2]);
    CHECK(asked[0] == 1.5f && asked[1] == -8.25f && asked[2] == -2.5f, "it is asked at the right place");
    CHECK(s[11] == 754 && s[12] == 6 && s[13] == 3, "its clock counts too: minute %g, day %g, moon %g", s[11], s[12], s[13]);
    set_map(-1);
    frame(), frame();
    snapshot(s);
    CHECK(s[2] == -1, "no map object: no map");
    set_map(1);
    state = before;
    clear_people();
    frame();
}

static void test_people() {
    CHECK(next_list().empty(), "nobody is in the world yet: no dots");
    add_people();
    next_list(), next_list(), next_list();
    auto all = next_list();
    for (auto& r : all) if (r.index > 2 && r.index < 1025 || r.index == 1800) printf("      %d %.24s\n", r.index, r.name);
    CHECK(all.size() == SHOWN && list.zone == state.zone, "%zu characters show, of %d", all.size(), SHOWN);
    const Row* g = find(all, 1);
    CHECK(g && !strcmp(g->name, "Goblin Bounty Hunter") && g->kind == 2 && g->group == 0 && g->east == -1.5f && g->north == 2.5f && g->height == 8.25f && g->map == 1,
          "name, kind, place and map of a monster");
    auto is = [&](int index, int kind, int group) { const Row* r = find(all, index); return r && r->kind == kind && r->group == group; };
    CHECK(is(2, 1, 0) && is(1025, 0, 1) && is(1026, 0, 0) && is(1027, 0, 2) && is(2303, 1, 1), "an NPC, a party member, a stranger, one of the alliance, a trust");
    CHECK(is(1800, 1, 3), "the player's own pet");

    launcher->chat.clear();
    launcher->command("who");
    frame(), frame(), frame();
    const size_t lines = launcher->chat.size();
    CHECK(lines == SHOWN + 1 && launcher->said("1 monster none") && lines <= 12, "\"rmap who\" lists them in %zu lines", lines);

    // Up to another floor: they are there at once, on no map until the game has said for two lists which one it is.
    characters[1].Movement.LocalPosition.Z = -120;
    all = next_list();
    g = find(all, 1);
    CHECK(g && g->height == 120 && g->map == -1, "somebody goes up: %g, map %d", g ? g->height : 0, g ? g->map : 0);
    next_list();
    all = next_list();
    g = find(all, 1);
    CHECK(g && g->map == 9, "and two lists later on the other map");
    set_map(1);
    frame();
    const Maps& maps = *set_map(1);
    const int calls = maps.calls;
    int frames = 0;
    // Not for long: everybody is asked for again after two seconds.
    for (const DWORD start = GetTickCount(); frames < 60 && GetTickCount() - start < 1000; ++frames) frame();
    CHECK(maps.calls - calls == frames, "nobody moves: the game is asked for no map but the player's, once a frame: %d in %d", maps.calls - calls, frames);

    table[1] = nullptr;
    CHECK(!find(next_list(), 1), "somebody goes away");
    characters[2].Render.Flags0 |= 0x4000;
    CHECK(!find(next_list(), 2), "the server hides somebody");

    state.visible = false;
    frame(), frame(), frame();
    CHECK(crowd().empty(), "nobody is left in a cutscene");
    state.visible = true;
    CHECK(next_list().size() == SHOWN - 2, "and they come back");
    // Zoning: the player is in no zone, and then in another one with other people.
    state.visible = false;
    frame();
    clear_people();
    frame(), frame();
    CHECK(crowd().empty(), "nobody is left between two zones");
    state.zone = 100, state.visible = true;
    *own_index = ME, add(ME, "Myself", 0xD), add(5, "Newcomer");
    all = next_list();
    if (all.empty()) all = next_list(); // the first of a zone
    CHECK(all.size() == 1 && find(all, 5) && list.zone == 100, "the next zone has its own: %zu, zone %u", all.size(), list.zone);
    // A zone change that no frame saw.
    state.zone = 101;
    bool clean = true;
    for (int i = 0; i < 4; ++i) frame(), crowd(), clean &= list.zone == 100 || list.count == 0;
    CHECK(clean && list.zone == 101, "nobody comes along to another zone");
    characters[ME].ActorPointer = 0;
    frame(), frame();
    CHECK(crowd().empty(), "the player is not in the world: no dots");
    clear_people();
    state = {};
    state.facing = -3.14159265f / 2;
    frame();
}

// ---- Doors ----

static void name_door(entity_t& e, const char* door) { memcpy(&e.DoorId, door, 4); }
static entity_t& add_door(int index, const char* door, UINT status) {
    entity_t& e = add(index, "Door");
    e.Type = 3, e.Status = status, e.Render.Flags0 = 0x40400200, e.Render.Flags1 = 0x880;
    name_door(e, door);
    return e;
}
// How a door stands after the next frame: 1 its way is free, 0 it is not, -1 the core does not hear of it.
static int stands(const char* door) {
    static Stands all[8];
    UINT zone = 0;
    frame();
    const UINT count = get_moving(all, &zone);
    for (UINT i = 0; i < min(count, 8u); ++i) if (!memcmp(all[i].door, door, 4) && zone == state.zone) return all[i].free;
    return -1;
}
static bool door_comes(const char* door) { return soon([&] { return stands(door) >= 0; }); }

static void test_doors() {
    CHECK(stands("_6ke") == -1, "nobody is in the world yet: no doors");
    *own_index = ME, add(ME, "Myself", 0xD);
    entity_t& bridge = add_door(90, "_6ke", 8);
    CHECK(door_comes("_6ke") && stands("_6ke") == 1, "a door comes, and its way is free");
    bridge.Status = 9;
    CHECK(stands("_6ke") == 0, "the core hears that it closes in the same frame");
    bridge.Status = 0;
    CHECK(stands("_6ke") == -1, "a status that no door has");
    bridge.Status = 8, bridge.Render.Flags1 |= 0x1000;
    CHECK(stands("_6ke") == -1, "out of date");
    bridge.Render.Flags1 &= ~0x1000, bridge.ActorPointer = 0;
    CHECK(stands("_6ke") == -1, "too far away");
    bridge.ActorPointer = 0xDEADBEEF;
    CHECK(stands("_6ke") == 1, "nobody looks at what is drawn for it");
    name_door(bridge, "_6kt");
    CHECK(stands("_6ke") == -1, "another door at its place");
    name_door(bridge, "_6ke"), table[90] = nullptr;
    CHECK(stands("_6ke") == -1, "it vanishes");
    table[90] = &bridge;
    CHECK(door_comes("_6ke"), "and is there again");

    launcher->chat.clear();
    launcher->command("who doors");
    frame(), frame(), frame();
    CHECK(launcher->chat.size() == 2 && launcher->said("90 door _6ke \"Door\" status 8 known"), "\"rmap who doors\" lists it");

    // Random bytes. They are no characters, as those have a number.
    static UINT noise[0x200][(sizeof(entity_t) + 3) / 4];
    srand(1);
    for (int round = 0; round < 40; ++round) {
        for (int i = 0; i < 0x200; ++i) {
            for (UINT& n : noise[i]) n = rand() << 17 ^ rand() << 5 ^ rand();
            entity_t& e = *(entity_t*)noise[i];
            e.ServerId = 0, e.Type = 3 + i % 3;
            table[0x700 + i] = &e;
        }
        for (int i = 0; i < 5; ++i) frame(), Sleep(10);
        if (round % 10 == 5) launcher->command("who doors"), launcher->command("who doors 400");
    }
    CHECK(stands("_6ke") == 1, "a table full of noise does no harm");
    std::fill(table + 0x700, table + 0x900, nullptr);

    state.zone = 100;
    CHECK(stands("_6ke") == -1, "none comes along to another zone");
    CHECK(door_comes("_6ke"), "which has its own a moment later");
    state.visible = false;
    frame(), frame();
    CHECK(stands("_6ke") == -1, "none in a cutscene");
    state = {};
    state.facing = -3.14159265f / 2;
    for (int i = 0; i < 60; ++i) add_door(100 + i, "_6kx", 8 + i % 2);
    CHECK(door_comes("_6ke"), "and back");
    for (int i = 0; i < 40; ++i) frame(), Sleep(10);
    const UINT before = allocations();
    for (int i = 0; i < 100; ++i) bridge.Status ^= 1, frame(), Sleep(10);
    CHECK(allocations() == before, "100 frames with doors allocate nothing: %u", allocations() - before);
    launcher->chat.clear();
    clear_people();
    frame();
}

// What the game draws for a lift, of which the DLL reads all up to the height.
static float lift_actor[0x5F0 / 4];
static UINT lifts_seen(Lift& first) {
    static Lift all[8];
    frame();
    const UINT count = get_lifts(all);
    first = all[0];
    return count;
}
// On its way up from 2 yalms below to 10 above.
static entity_t& add_lift() {
    entity_t& lift = add_door(67, "@6l0", 0xB);
    lift.Type = 4, lift.ActorPointer = (uintptr_t)lift_actor;
    *(void**)lift_actor = in_game<void*>("lift_class");
    lift_actor[0x5D0 / 4] = 2, lift_actor[0x5D4 / 4] = -10, lift_actor[0x5EC / 4] = -4;
    return lift;
}
static void test_lifts() {
    Lift l;
    *own_index = ME, add(ME, "Myself", 0xD);
    entity_t& lift = add_lift();
    CHECK(soon([&] { return lifts_seen(l) == 1; }) && !memcmp(l.door, "@6l0", 4) && l.height == 4 && l.way == 1, "a lift on its way up: %.0f %d", l.height, l.way);
    lift_actor[0x5EC / 4] = -10;
    CHECK(lifts_seen(l) == 1 && l.height == 10 && l.way == 0, "at its end");
    lift.Status = 0xA;
    CHECK(lifts_seen(l) == 1 && l.way == -1, "and down again");
    *(void**)lift_actor = in_game<void*>("ship_class");
    CHECK(lifts_seen(l) == 0, "a ship is drawn for it");
    *(void**)lift_actor = in_game<void*>("lift_class");
    for (uintptr_t bad : {(uintptr_t)0, (uintptr_t)1, (uintptr_t)0xDEADBEEF, (uintptr_t)-8}) {
        lift.ActorPointer = bad;
        CHECK(lifts_seen(l) == 0, "drawn at the address %08x, where nothing is", UINT(bad));
    }
    lift.ActorPointer = (uintptr_t)lift_actor;
    for (UINT bad : {0u, 9u, 0xCu, ~0u}) {
        lift.Status = bad;
        CHECK(lifts_seen(l) == 0, "the status %x", bad);
    }
    lift.Status = 0xA;
    for (float bad : {NAN, INFINITY, -1e30f}) for (int at : {0x5D0, 0x5EC}) {
        const float good = std::exchange(lift_actor[at / 4], bad);
        CHECK(lifts_seen(l) == 0, "%f at %x", bad, at);
        lift_actor[at / 4] = good;
    }
    CHECK(lifts_seen(l) == 1, "and there again");
    clear_people();
    frame();
}
// What the game draws for a ship, of which the DLL reads all up to the direction.
static float ship_actor[0x74C / 4];
static UINT ships_seen(Ship& first) {
    static Ship all[8];
    frame();
    const UINT count = get_ships(all);
    first = all[0];
    return count;
}
static entity_t& add_ship() {
    entity_t& ship = add_door(99, "", 0x12);
    ship.Type = 5, ship.ActorPointer = (uintptr_t)ship_actor;
    *(void**)ship_actor = in_game<void*>("ship_class");
    ship_actor[0x734 / 4] = -36, ship_actor[0x738 / 4] = 2, ship_actor[0x73C / 4] = -77, ship_actor[0x748 / 4] = 0;
    return ship;
}
static void test_ships() {
    Ship s;
    *own_index = ME, add(ME, "Myself", 0xD);
    entity_t& ship = add_ship();
    CHECK(soon([&] { return ships_seen(s) == 1; }) && s.east == -36 && s.north == -77 && s.up == -2, "a ship comes: %.0f %.0f %.0f", s.east, s.north, s.up);
    CHECK(fabs(s.heading - 1.5708f) < 0.001f, "its bow points east: %.3f", s.heading);
    ship_actor[0x734 / 4] = -35;
    CHECK(ships_seen(s) == 1 && s.east == -35, "the core has it in each frame");
    ship.Render.Flags0 |= 0x4000;
    CHECK(ships_seen(s) == 0, "gone");
    ship.Render.Flags0 &= ~0x4000, *(void**)ship_actor = ship_actor;
    CHECK(ships_seen(s) == 0, "something else is drawn for it");
    for (uintptr_t bad : {(uintptr_t)0, (uintptr_t)1, (uintptr_t)0xDEADBEEF, (uintptr_t)-8}) {
        ship.ActorPointer = bad;
        CHECK(ships_seen(s) == 0, "drawn at the address %08x, where nothing is", UINT(bad));
    }
    // At the very end of what can be read.
    BYTE* pages = (BYTE*)VirtualAlloc(nullptr, 0x2000, MEM_RESERVE, PAGE_NOACCESS);
    VirtualAlloc(pages, 0x1000, MEM_COMMIT, PAGE_READWRITE);
    *(void**)(pages + 0xF00) = in_game<void*>("ship_class"), ship.ActorPointer = (uintptr_t)pages + 0xF00;
    CHECK(ships_seen(s) == 0, "one that ends where no memory is");
    VirtualFree(pages, 0, MEM_RELEASE);
    ship.ActorPointer = (uintptr_t)ship_actor, *(void**)ship_actor = in_game<void*>("ship_class");
    for (float bad : {NAN, INFINITY, -1e30f}) for (int at : {0x734, 0x738, 0x73C, 0x748}) {
        const float good = std::exchange(ship_actor[at / 4], bad);
        CHECK(ships_seen(s) == 0, "%f at %x", bad, at);
        ship_actor[at / 4] = good;
    }
    CHECK(ships_seen(s) == 1, "and there again");
    const UINT before = allocations();
    for (int i = 0; i < 100; ++i) ship_actor[0x734 / 4] += 1, frame(), Sleep(10);
    CHECK(allocations() == before, "100 frames with a ship allocate nothing: %u", allocations() - before);
    clear_people();
    frame();
}

static int target_seen() {
    float s[21];
    frame(), frame();
    snapshot(s);
    return int(s[10]);
}
static void test_target() {
    CHECK(target_seen() == -1, "no target object: no target");
    add_people();
    target = {};
    *target_object = &target;
    CHECK(target_seen() == -1, "no target");
    target.Targets[0].Index = 2;
    CHECK(target_seen() == -1, "one that the game does not show as target");
    target.Targets[0].IsActive = 1;
    CHECK(target_seen() == 2, "a target");
    target.Targets[1] = target.Targets[0], target.Targets[0].Index = 1025, target.IsSubTargetActive = 1;
    CHECK(target_seen() == 2, "it stays while a sub target is chosen");
    target.Targets[0].IsActive = 0;
    CHECK(target_seen() == 2, "also when that is not there");
    target.IsSubTargetActive = 0, target.Targets[0].IsActive = 1, target.Targets[0].Index = 0x900;
    CHECK(target_seen() == -1, "an index beyond the table is none");
    target.Targets[0].Index = 2;
    state.visible = false;
    CHECK(target_seen() == -1, "none in a cutscene");
    state.visible = true;
    clear_people();
    frame();
}

static double seconds() {
    LARGE_INTEGER per_second, now;
    QueryPerformanceFrequency(&per_second), QueryPerformanceCounter(&now);
    return double(now.QuadPart) / per_second.QuadPart;
}

// 200 characters, all of them walking, and a game that takes 5 microseconds for each map.
static void test_a_full_town() {
    add_people();
    for (int i = 0; i < 200 - SHOWN; ++i) add(1100 + i, "Somebody", 1);
    set_map(1)->slow = true;
    next_list(), next_list();
    CHECK(crowd().size() == 200, "a town with %zu characters", crowd().size());
    const UINT before = allocations(), first = list.number;
    const double start = seconds();
    for (int i = 0; i < 300; ++i) {
        for (int n = 1100; n < 1300; ++n) characters[n].Movement.LocalPosition.X += 0.1f;
        frame(), Sleep(10);
    }
    const double time = seconds() - start;
    crowd();
    CHECK(allocations() == before, "300 frames with it allocate nothing: %u", allocations() - before);
    const double lists = (list.number - first) / time;
    CHECK(lists > 3.5 && lists <= 5, "%.1f lists a second at %.0f frames a second", lists, 300 / time);
    set_map(1)->slow = false;
    launcher->chat.clear();
    launcher->command("stats");
    frame(), frame();
    for (auto& line : launcher->chat) if (line.find("characters") != std::string::npos) printf("      %s\n", line.c_str());
    launcher->chat.clear();
    clear_people();
    frame();
}

// ---- Widescan ----

// The core has heard so many packets since the last look, and the last one was this.
static UINT heard_before = 0;
static bool heard(UINT count, const char* want) {
    char text[300];
    frame(), frame();
    const UINT now = get_heard(text), new_ones = now - heard_before;
    heard_before = now;
    const bool ok = new_ones == count && (!count || strstr(text, want));
    if (!ok) printf("      %u packets, the last: %s\n", new_ones, text);
    return ok;
}
static bool can_scan() {
    float s[21];
    frame(), frame();
    snapshot(s);
    return s[15] == 1;
}

static void test_packets() {
    const Bytes scan = {0xF4, 4, 7, 0, 1, 0, 0, 0}, track = {0xF5, 4, 7, 0, 0x4A, 1, 0, 0}, stop = {0xF6, 4, 7, 0, 0, 0, 0, 0};
    const Bytes begins = {0xF6, 4, 7, 0, 1, 0, 0, 0};
    Bytes found(28), position(24);
    found[0] = 0xF4, found[1] = 0x0E, found[4] = 0x4A, found[5] = 1, found[6] = 15, found[7] = 2, found[8] = 21, found[10] = 0xD8, found[11] = 0xFF;
    position[0] = 0xF5, position[1] = 0x0C, position[16] = 15, position[18] = 9, position[20] = 1;
    const float where[3] = {1.5f, -2.0f, 3.5f};
    memcpy(&position[4], where, sizeof where);

    outbox.clear();
    for (int i = 0; i < 50; ++i) frame();
    heard(0, ""), heard_before = get_heard(std::vector<char>(300).data());
    CHECK(outbox.empty(), "nothing goes to the server by itself");
    state.east = 5, state.north = -6, state.height = 7;
    frame();
    jobs_asked = 0;
    bool untouched = !launcher->packet(true, 0xF4, scan);
    CHECK(heard(1, "Sent(Scan)") && jobs_asked == 1, "a scan is heard, and the jobs are asked for once");
    char text[300];
    get_heard(text);
    CHECK(strstr(text, "zone: 245") && strstr(text, "east: 5.0") && strstr(text, "north: -6.0") && strstr(text, "height: 7.0") &&
              strstr(text, "[Job { number: 11, level: 40 }, Job { number: 9, level: 20 }]"), "with the place and the jobs of that moment: %s", text);
    untouched &= !launcher->packet(true, 0xF5, track);
    CHECK(heard(1, "Sent(Track(330))"), "tracking is heard");
    untouched &= !launcher->packet(true, 0xF6, stop);
    CHECK(heard(1, "Sent(Stop)"), "its end is heard");
    untouched &= !launcher->packet(false, 0xF6, begins);
    CHECK(heard(1, "List(true)"), "a list begins");
    untouched &= !launcher->packet(false, 0xF4, found);
    CHECK(heard(1, "index: 330, level: 15, kind: Monster, away: [21.0, -40.0]"), "a result");
    untouched &= !launcher->packet(false, 0xF5, position);
    CHECK(heard(1, "At { index: 9, at: World { east: 1.5, north: 3.5, height: 2.0 } }"), "a position");
    untouched &= !launcher->packet(false, 0x0A, Bytes(256)) && !launcher->packet(false, 0x0B, Bytes(28));
    CHECK(heard(2, "Zone") && jobs_asked == 1, "a zone begins and ends, and nobody asked for the jobs again");

    for (auto& whole : {found, position, begins}) for (size_t n = 0; n < whole.size(); ++n)
        untouched &= !launcher->packet(false, whole[0], Bytes(whole.begin(), whole.begin() + n));
    for (auto& whole : {scan, track, stop}) for (size_t n = 0; n < whole.size(); ++n)
        untouched &= !launcher->packet(true, whole[0], Bytes(whole.begin(), whole.begin() + n));
    untouched &= !launcher->packet(false, 0x0D, Bytes(100, 0xFF)) && !launcher->packet(true, 0x15, Bytes(32));
    CHECK(heard(0, ""), "short ones and others are not");
    Bytes longer = found;
    longer.resize(1000, 0xFF);
    untouched &= !launcher->packet(false, 0xF4, longer);
    CHECK(heard(1, "index: 330") && untouched, "a long one is, and no packet was changed or kept");
    if (auto* a = Ashita_::self) {
        CHECK(!a->packet(true, 0xF4, scan, true) && heard(0, ""), "one that somebody else keeps never got to the server");
        CHECK(!a->plugin->HandleIncomingPacket(0xF4, 28, nullptr, nullptr, 0, nullptr, false, false) && heard(0, ""), "one without bytes");
    }
    // More than there is room for between two frames.
    for (int i = 0; i < 700; ++i) launcher->packet(false, 0xF4, found);
    frame(), frame(), frame(), frame();
    CHECK(heard(700, "index: 330"), "700 between two frames all arrive");

    order(1, 0), order(2, 330), order(3, 0);
    frame(), frame();
    const Bytes want[3] = {{0xF4, 4, 0, 0, 1, 0, 0, 0}, {0xF5, 4, 0, 0, 0x4A, 1, 0, 0}, {0xF6, 4, 0, 0, 0, 0, 0, 0}};
    bool right = outbox.size() == 3;
    for (int i = 0; right && i < 3; ++i) right &= outbox[i].first == 0xF4 + i && outbox[i].second == want[i];
    CHECK(right, "what the core wants to send goes out, in order: %zu", outbox.size());
    for (int i = 0; i < 20; ++i) frame();
    CHECK(outbox.size() == 3, "once");
    state.visible = false;
    frame(), order(1, 0);
    for (int i = 0; i < 5; ++i) frame();
    state.visible = true;
    for (int i = 0; i < 5; ++i) frame();
    CHECK(outbox.size() == 3, "nothing goes out in a cutscene, nor later");
    outbox.clear();

    add_people();
    next_list();
    char names[3][24];
    get_names(names);
    CHECK(!strcmp(names[0], "Goblin Bounty Hunter") && !strcmp(names[1], "too far") && !strcmp(names[2], "Somebody far away"),
          "the names of all in the zone are known, also of those without a character: %s, %s, %s", names[0], names[1], names[2]);
    void** zone_names = in_game<void**>("name_list");
    void* const kept = *zone_names;
    *zone_names = nullptr;
    next_list(), get_names(names);
    CHECK(!strcmp(names[0], "Goblin Bounty Hunter") && !names[2][0], "without that list, only those with a character");
    *zone_names = kept;
    // Where the game allows a widescan.
    CHECK(can_scan(), "zone 245, map 1: a widescan is allowed");
    static BYTE large[0x600];
    characters[ME].ActorPointer = (uintptr_t)large;
    large[0x5E2] = 1;
    CHECK(!can_scan(), "not on something that moves");
    large[0x5E2] = 0;
    CHECK(can_scan(), "and then again");
    auto set_mog_house = in_game<void (*)(bool)>("set_mog_house");
    set_mog_house(true);
    CHECK(!can_scan(), "not in a Mog House");
    set_mog_house(false);
    set_map(9), state.map = 9;
    CHECK(can_scan(), "a map that is not in the list, but the zone has a first one");
    set_map(1), state.map = 1, state.zone = 100;
    CHECK(!can_scan(), "one without that");
    set_map(3), state.map = 3;
    CHECK(can_scan(), "one that is in the list");
    state.zone = 102, state.map = 1, set_map(1);
    CHECK(!can_scan(), "nothing behind the end of the list counts");
    state = {}, state.facing = -3.14159265f / 2;
    clear_people();
    CHECK(!can_scan(), "nor while the player is not in the world");

    launcher->packet(true, 0xF4, scan);
    launcher->unload(), load();
    CHECK(map_comes() && scanned() >= 0 && scanned() < 5, "the next start knows of the last scan: %.2f s", scanned());
    launcher->command("rotate");
    frame();
    launcher->chat.clear();
}

static void hold(Key k, bool down) {
    SPOIL(Ashita_::self->key(k, down ? Down : Up));
}
// A whole press with the modifiers around it. True: the game got nothing of it but the modifiers.
static bool press(Key k, std::vector<Key> with = {}) {
    auto* launcher = Ashita_::self;
    for (Key m : with) hold(m, true);
    const bool ours = launcher->key(k, Down);
    SPOIL(launcher->key(k, Again) != ours);
    frame(), frame();
    SPOIL(launcher->key(k, Again) != ours);
    for (Key m : with) hold(m, false);
    SPOIL(launcher->key(k, Up) != ours);
    return ours;
}

static bool full_there() { return at(450, 450) == 0x2060A0; }
static bool full_gone() { return frame() == D3D_OK && frame() == D3D_OK && !full_there(); }
// In each of these frames one map is drawn, once.
static bool whole_frames(int n) {
    bool ok = true;
    for (int i = 0; i < n; ++i) {
        const UINT before = frames();
        ok &= frame() == D3D_OK && frames() == before + 1 && map_there();
    }
    return ok;
}

static int system_menus = 0;

static void test_keys(Ashita_& a) {
    hold(ALT, true);
    const DWORD then = GetTickCount() - 5000;
    DIDEVICEOBJECTDATA old[2] = {{M.code, 0x80, then, 1}, {M.code, 0, then + 60, 2}};
    DWORD count = 2;
    a.key_changes(nullptr, sizeof *old, old, &count, 0, 2);
    frame();
    CHECK(count == 2 && !soon(full_there), "a press from long ago does nothing");
    hold(ALT, false);
    CHECK(system_menus == 1, "Alt alone opens the window's menu");
    system_menus = 0;

    CHECK(!press(ESCAPE) && !press(M) && !press(W) && full_gone(), "without the full map, Escape and single letters are the game's");
    CHECK(press(M, {ALT}) && soon(full_there), "Alt+M opens the full map, and the game gets nothing of it");
    CHECK(!press(M) && !press(W, {ALT}) && !press(M, {CTRL, ALT}) && full_there(), "M, Alt+W and Ctrl+Alt+M are the game's");
    state.typing = true;
    CHECK(!press(M, {ALT}) && !press(ESCAPE) && !full_gone(), "all keys are the game's while the player types");
    state.typing = false;
    CHECK(press(ESCAPE) && full_gone(), "Escape closes it, and the game gets nothing of it");
    CHECK(!press(ESCAPE), "the next Escape is the game's");
    press(M, {ALT}), soon(full_there);
    launcher->command("pin");
    frame(), frame();
    CHECK(!press(ESCAPE) && !full_gone(), "Escape is the game's while the map is pinned");
    CHECK(press(M, {ALT}) && full_gone(), "Alt+M closes a pinned one");
    CHECK(system_menus == 0, "Alt+M does not open the window's menu");

    Sleep(300); // two presses in a row are no quicker by hand
    hold(ALT, true);
    a.blocked = true, a.order = 0; // the message first
    const bool ours = a.key(M, Down);
    CHECK(!ours && !a.key(M, Up) && full_gone(), "a press that somebody else keeps is not ours in any way");
    a.blocked = false;
    Sleep(300);
    a.message(M, true);
    CHECK(soon(full_there), "a new one does");
    hold(ALT, false);
    a.deaf = true, a.message(M, false), a.deaf = false; // the release went to another window
    CHECK(press(M, {ALT}) && full_gone(), "a lost release does not spoil the next press");

    // Presses shorter than a frame. The messages are over when the game reads the list.
    Sleep(300);
    a.message(ALT, true);
    const DWORD now = GetTickCount();
    a.message(M, true), a.message(M, false), a.message(ALT, false);
    DIDEVICEOBJECTDATA all[4] = {{ALT.code, 0x80, now, 1}, {M.code, 0x80, now, 2}, {M.code, 0, now + 1, 3}, {ALT.code, 0, now + 1, 4}};
    count = 4;
    a.key_changes(nullptr, sizeof *all, all, &count, 1, 4);
    CHECK(count == 4, "a look at the list that leaves it as it is");
    a.key_changes(nullptr, sizeof *all, all, &count, 0, 4);
    CHECK(count == 2 && all[0].dwSequence == 1 && all[1].dwSequence == 4 && soon(full_there) && !full_gone(), "a short press acts once");
    // And the other way round: when the game reads the list, all keys are up again.
    Sleep(300);
    const DWORD again = GetTickCount();
    DIDEVICEOBJECTDATA first[4] = {{ALT.code, 0x80, again, 1}, {M.code, 0x80, again, 2}, {M.code, 0, again + 1, 3}, {ALT.code, 0, again + 1, 4}};
    count = 4;
    a.key_changes(nullptr, sizeof *first, first, &count, 0, 4);
    a.message(ALT, true), a.message(M, true), a.message(M, false), a.message(ALT, false);
    CHECK(count == 2 && full_gone(), "also when the list comes first");
    a.key_state(nullptr, 256, nullptr), a.key_changes(nullptr, sizeof *all, nullptr, nullptr, 0, 0); // nothing to read

    state.visible = false;
    frame(), frame();
    Sleep(300);
    CHECK(!press(M, {ALT}), "Alt+M is the game's in a cutscene");
    state.visible = true;
    CHECK(map_comes() && full_gone(), "and nothing opens after it");
    CHECK(!spoiled, "each press went to one receiver as a whole, and nothing else was touched");
}

// Windower's `bind` keeps the keys from the game. The DLL says which.
static void test_binds(Windower& w) {
    frame(), frame();
    CHECK(w.opens() == "%!m" && !w.closes(), "Alt+M can open the full map: %s", w.opens().c_str());
    w.command("full");
    CHECK(soon(full_there) && w.opens() == "%!m" && w.closes(), "it closes it too, and so does Escape");
    w.command("pin");
    frame(), frame();
    CHECK(w.opens() == "%!m" && !w.closes(), "Escape is the game's while the map is pinned");
    w.command("pin");
    state.menu_open = true;
    frame(), frame();
    CHECK(w.opens().empty() && !w.closes(), "both are the game's while a menu hides the map");
    state.menu_open = false;
    frame(), frame();
    CHECK(w.closes(), "and come back");
    state.visible = false;
    frame(), frame();
    CHECK(w.opens().empty() && !w.closes(), "neither in a cutscene");
    state.visible = true;
    frame(), frame();
    w.command("close");
    CHECK(full_gone() && !w.closes(), "\"rmap close\" closes it");
}

static void test_pads(Ashita_& a) {
    const int BUTTON = 48;
    auto open = [] { Sleep(300); launcher->command("full"); return soon(full_there); };
    auto xback = [&](int v) { return a.xinput(5, v); };
    CHECK(!xback(1) && !xback(0), "without the full map, the gamepad's back button is the game's");
    CHECK(open() && xback(1) && full_gone() && xback(0) && asked("Escape"), "it closes the full map, and the game gets nothing of it");
    CHECK(open() && !a.xinput(4, 1) && !a.xinput(4, 0) && !a.xinput(16, 255) && !a.xinput(20, -32768) && !full_gone(), "other buttons and sticks are the game's");
    CHECK(!a.xinput(5, 1, true) && !xback(0) && !full_gone(), "so is a press that somebody else keeps");
    CHECK(!a.xinput(5, 1, true) && !a.direct_input(BUTTON + 8, 128) && !a.direct_input(BUTTON + 8, 0) && !xback(0) && !full_gone(), "also when it comes in two ways");
    Sleep(300);
    CHECK(xback(1) && full_gone() && open() && xback(1) && full_gone() && xback(0), "a lost release does not spoil the next press");

    auto button = [&](int n, int v) { return a.direct_input(BUTTON + n - 1, v); };
    CHECK(open() && !button(7, 128) && !button(7, 0) && !a.direct_input(0, 128) && !full_gone(), "without XInput: button 7 and a stick are the game's");
    CHECK(button(9, 128) && full_gone() && button(9, 0), "button 9 closes the full map");
    launcher->chat.clear();
    launcher->command("pad 7");
    frame();
    CHECK(launcher->said("Button 7") && open() && !button(9, 128) && !button(9, 0) && button(7, 128) && full_gone() && button(7, 0), "after \"rmap pad 7\" button 7 does");
    launcher->command("pad 9");
    open();
    launcher->command("pin");
    frame(), frame();
    CHECK(!xback(1) && !xback(0) && !button(9, 128) && !button(9, 0) && !full_gone(), "a pinned map stays, and the button is the game's");
    launcher->command("full");
    CHECK(full_gone() && !a.xpad(nullptr, nullptr, false, false) && !a.pad(nullptr, nullptr, false, false) && !spoiled, "nothing was changed on the way");

    a.unload();
    a.no_pads = true;
    load();
    CHECK(map_comes() && !a.pad && a.xpad && a.key_message && a.callback, "one kind of device is missing: the others work");
    a.unload();
    a.no_pads = false;
    load();
    map_comes();
    launcher->command("rotate");
}

// Everything is where it belongs, in the first frame already: the full map over the interface but under a menu, the minimap under
// both or, on `top`, over both.
static bool layered(bool top) {
    float s[21];
    const bool one = whole_frames(1);
    snapshot(s);
    const bool under = at(450, 450) != WORLD ? s[7] == 1 : !top;
    // Ashita tells of the state at the end of a frame, for the next one.
    return one && under == menu_over_map() && (launcher == Ashita_::self || s[7] == state.menu_open);
}

static void test_full_map() {
    launcher->mouse(0, 700, 500);
    state.visible = false;
    frame(), frame();
    launcher->command("full");
    frame(), frame();
    state.visible = true;
    CHECK(map_comes() && full_gone(), "nothing opens for later while everything hides");
    launcher->command("full");
    CHECK(whole_frames(3) && soon(full_there) && whole_frames(1) && !menu_over_map(), "the full map lies over the interface");
    state.menu_open = true;
    float s[21];
    CHECK(whole_frames(4) && !full_there() && menu_over_map() && (snapshot(s), s[7] == 1), "it leaves for a menu");
    state.menu_open = false;
    CHECK(whole_frames(4) && full_there() && !menu_over_map() && (snapshot(s), s[7] == 0), "and comes back after it");
    launcher->command("pin");
    CHECK(whole_frames(4) && full_there() && !menu_over_map(), "pinned: over the interface");
    state.menu_open = true;
    CHECK(whole_frames(4) && full_there() && menu_over_map(), "pinned: under a menu");
    state.menu_open = false;
    CHECK(whole_frames(4) && full_there() && !menu_over_map(), "and over the interface again");
    for (bool top : {false, true}) for (bool pinned : {true, false}) {
        launcher->command(top ? "top" : "under");
        frame(), frame();
        bool right = true;
        int seen = 0;
        for (int i = 0; i < 40; ++i) state.menu_open = i % 5 > 2 || i % 7 == 0, right &= layered(top), seen += full_there();
        CHECK(right && (pinned ? seen == 40 : seen > 10 && seen < 30), "menus open and close all the time, %s, minimap %s: %d of 40 frames show the full map",
              pinned ? "pinned" : "not pinned", top ? "on top" : "under", seen);
        state.menu_open = false;
        launcher->command("pin");
        frame(), frame();
    }
    launcher->command("under"), launcher->command("pin"), launcher->command("pin");
    CHECK(whole_frames(3) && full_there(), "no menu any more");
    launcher->command("full");
    full_gone();
    const int before = textures;
    launcher->command("full");
    CHECK(soon(full_there) && textures == before, "opened again, it needs no new texture: %d", textures - before);

    // Every frame shows the mouse where it was last, also while a press is ours.
    CHECK(launcher->mouse(1, 300, 300) && asked("Hold(Map, [") && at(300, 300) == 0xFFFFFF, "a press on the full map holds it");
    bool follows = true;
    for (int i = 1; i <= 10; ++i) {
        const int x = 300 + 10 * i, y = 300 + 7 * i;
        follows &= !launcher->mouse(0, x, y) && frame() == D3D_OK && at(x, y) == 0xFF0000 && (snapshot(s), hypotf(s[8] - x, s[9] - y) < 2);
    }
    CHECK(follows, "it follows the mouse without a frame between: %g %g", s[8], s[9]);
    CHECK(launcher->mouse(2, 700, 500) && asked("Drop(["), "the release is ours, also outside");
    launcher->mouse(1, 300, 300), frame(), frame();
    real_button(false); // outside the window, where nobody hears of it
    CHECK(!launcher->mouse(0, 330, 330) && asked("Drop([") && frame() == D3D_OK && at(330, 330) == 0xFFFFFF, "a lost release ends with the next move");
    CHECK(!launcher->mouse(1, 600, 500) && !launcher->mouse(2, 600, 500), "and the next click is the game's");
    CHECK(launcher->mouse(10, 300, 300, 120) && asked("ZoomAt { closer: true"), "the wheel zooms at the mouse");
    CHECK(!launcher->mouse(1, 600, 500) && !launcher->mouse(2, 300, 300), "a press outside of it is the game's");

    test_quiet_frames();
    for (auto [w, h] : {std::pair{1024, 768}, {3840, 2160}, {640, 480}, {800, 600}}) {
        const HRESULT hr = reset(w, h);
        CHECK(SUCCEEDED(hr) && soon(full_there), "reset to %dx%d with the full map open: %08lx, and it comes back", w, h, hr);
    }
    for (int i = 0; i < 310; ++i) frame();
    launcher->chat.clear();
    launcher->command("stats");
    frame(), frame();
    for (auto& line : launcher->chat) printf("      full map: %s\n", line.c_str());
    launcher->chat.clear();
    launcher->unload();
    CHECK(map_gone(), "unloaded with the full map open");
    HRESULT hr = reset(1024, 768);
    CHECK(SUCCEEDED(hr) && SUCCEEDED(reset(800, 600)), "nothing of ours is left on the device: reset gives %08lx", hr);
    load();
    CHECK(map_comes(), "loaded");
    launcher->command("rotate");
}

// The keyboard itself, as the game and everybody else sees it.
static IDirectInputDevice8A* keyboard;
static int window_keys = 0, hook_keys = 0;
// The same keyboard for programs with wide characters, which the other hands its calls to, and DirectInput's own function for its
// state, without whatever the map puts before it.
static IDirectInputDevice8W* wide;
static HRESULT(__stdcall* real_state)(IDirectInputDevice8W*, DWORD, void*);
static LRESULT __stdcall other_hook(int code, WPARAM w, LPARAM l) {
    if (code == HC_ACTION && !(l >> 31 & 1)) ++hook_keys;
    return CallNextHookEx(nullptr, code, w, l);
}
// Before the map is loaded, which may put its own functions into the table that all keyboards share.
static void make_keyboard() {
    IDirectInput8A* input;
    CHECK(SUCCEEDED(DirectInput8Create(GetModuleHandleA(nullptr), DIRECTINPUT_VERSION, IID_IDirectInput8A, (void**)&input, nullptr)), "DirectInput");
    input->CreateDevice(GUID_SysKeyboard, &keyboard, nullptr);
    CHECK(SUCCEEDED(keyboard->QueryInterface(IID_IDirectInputDevice8W, (void**)&wide)), "DirectInput has a keyboard");
    real_state = (*(decltype(real_state)**)wide)[9];
}
static void use_keyboard() {
    DIPROPDWORD room = {{sizeof room, sizeof room.diph, 0, DIPH_DEVICE}, 32};
    keyboard->SetDataFormat(&c_dfDIKeyboard), keyboard->SetProperty(DIPROP_BUFFERSIZE, &room.diph);
    keyboard->SetCooperativeLevel(window, DISCL_NONEXCLUSIVE | DISCL_BACKGROUND);
    CHECK(SUCCEEDED(keyboard->Acquire()), "a keyboard");
    SetWindowsHookExA(WH_KEYBOARD, other_hook, nullptr, GetCurrentThreadId());
}
// DirectInput hears of a key by a thread of its own, some time after the window. Until then nobody can say whether the map lets it
// through or keeps it.
static bool heard(Key k, bool down) {
    for (const double start = seconds(); seconds() - start < 5; Sleep(1)) {
        BYTE keys[256] = {};
        if (SUCCEEDED(real_state(wide, 256, keys)) && !(keys[k.code] & 0x80) == !down) return true;
        messages();
    }
    return false;
}
// In how many of the four ways a change of this key arrived.
static int arrives(Key k, bool down) {
    window_keys = hook_keys = 0;
    keybd_event(k.vk, k.code & 0x7F, (down ? 0 : KEYEVENTF_KEYUP) | (k.code >> 7 ? KEYEVENTF_EXTENDEDKEY : 0), 0);
    messages();
    if (!heard(k, down)) CHECK(false, "DirectInput never heard of the key %02x", k.code);
    BYTE keys[256] = {};
    DIDEVICEOBJECTDATA list[32];
    DWORD count = 32, n = 0;
    keyboard->GetDeviceState(256, keys);
    keyboard->GetDeviceData(sizeof *list, list, &count, 0);
    for (DWORD i = 0; i < count; ++i) n += list[i].dwOfs == k.code && !(list[i].dwData & 0x80) == !down;
    return (window_keys > 0) + (hook_keys > 0) + (keys[k.code] != 0) + (n > 0);
}
static int tap(Key k) {
    const int all = arrives(k, true);
    return all + (arrives(k, false) > 0 ? 10 : 0);
}
static const int GAMES = 14; // all four, and the list has the release
static bool typed(const char* want) {
    char text[300];
    frame(), get_typed(text);
    const bool same = !strcmp(text, want);
    if (!same) printf("      typed: %s\n", text);
    return same;
}
static void set_clipboard(const wchar_t* text);
static void begin_to_type() { launcher->command("back"), frame(), frame(), frame(); }

static void test_typing() {
    static const Key A = {'A', DIK_A}, SHIFT = {VK_LSHIFT, DIK_LSHIFT}, LEFT = {VK_LEFT, DIK_LEFT}, ENTER = {VK_RETURN, DIK_RETURN}, V = {'V', DIK_V}, EIGHT = {VK_UP, DIK_NUMPAD8};
    auto key = [](Key k, bool down) { return arrives(k, down); };
    CHECK(tap(A) == GAMES && typed(""), "nobody types: the game gets every key");
    key(W, true);
    begin_to_type();
    CHECK(tap(A) == 0 && typed("Letter('a') "), "a name is typed: the game gets nothing");
    CHECK(key(W, true) > 0 && key(W, false) > 0 && typed(""), "but it keeps the key that was down before");
    CHECK(tap(W) == 0 && typed("Letter('w') "), "until the next press");
    tap(ENTER), typed("Enter "); key(EIGHT, true);
    begin_to_type();
    CHECK(key(EIGHT, true) == 3 && key(EIGHT, false) > 0 && typed(""), "also one of the number pad without Num Lock");
    const bool quiet = !key(SHIFT, true) && !tap(A) && !key(SHIFT, false) && !tap(LEFT) && !tap(M);
    CHECK(quiet && typed("Letter('A') Left Letter('m') "), "capitals and arrows");
    set_clipboard(L"Caf\x00e9");
    const bool kept = !key(CTRL, true) && !tap(V) && !tap(A) && !key(CTRL, false);
    CHECK(kept && typed("") && (Sleep(200), typed("Pasted(Caf\u00e9) ")), "a text from the clipboard, and no letters while Ctrl is down");
    CHECK(!key(ALT, true) && !tap(M) && !key(ALT, false) && typed("") && system_menus == 0, "Alt does nothing");
    const bool passes = !key(ALT, true) && key(ENTER, true) == 2 && !key(ENTER, false) && !key(ALT, false);
    CHECK(passes && typed(""), "Alt+Enter is for the window, and the game reads no Enter");
    CHECK(!key(ENTER, true) && typed("Enter ") && !key(ENTER, true) && (frame(), !key(ENTER, true)) && !key(ENTER, false), "Enter ends it, and the game gets nothing of that");
    CHECK(tap(A) == GAMES && typed(""), "all keys are the game's again");
    Sleep(600), frame();
    CHECK(tap(A) == GAMES && tap(ENTER) == GAMES && typed(""), "also later");

    state.menu_open = true, frame(), frame();
    CHECK(tap(A) == GAMES && typed(""), "a menu of the game is open and gets the keys");
    begin_to_type();
    const bool kept_from_menu = !tap(A) && !tap(LEFT) && !tap(ENTER);
    CHECK(kept_from_menu && typed("Letter('a') Left Enter "), "a name is typed over it: the menu gets nothing");
    CHECK(tap(LEFT) == GAMES && tap(ENTER) == GAMES && typed(""), "and afterwards every key again");
    state.menu_open = false, frame(), frame();

    begin_to_type();
    CHECK(tap(ESCAPE) == 0 && typed("Escape ") && tap(A) == GAMES, "Escape ends it too");
    begin_to_type();
    state.visible = false, frame(), frame();
    CHECK(tap(A) == GAMES && typed(""), "a cutscene ends it");
    state.visible = true, frame(), frame();
    begin_to_type();
    CHECK(tap(A) == 0, "again");
    Sleep(2000);
    CHECK(tap(A) == 0 && typed("Letter('a') Letter('a') "), "the game stood still for a while, and nothing is lost");
    Sleep(3100);
    CHECK(tap(A) == GAMES, "the map does not come to its turn any more");
    launcher->command("in"), frame(), frame(), typed("Letter('a') ");
    begin_to_type();
    launcher->unload();
    CHECK(tap(A) == GAMES, "the unload ends it at once");
    load();
    CHECK(map_comes(), "and the map comes back");
    launcher->command("rotate");
    frame();
}

static std::string clipboard() {
    std::string text;
    if (OpenClipboard(window)) {
        if (HANDLE h = GetClipboardData(CF_UNICODETEXT)) {
            for (auto* c = (const wchar_t*)GlobalLock(h); *c; ++c) text += char(*c);
            GlobalUnlock(h);
        }
        CloseClipboard();
    }
    return text;
}
static void set_clipboard(const wchar_t* text) {
    HGLOBAL h = GlobalAlloc(GMEM_MOVEABLE, 100);
    wcscpy_s((wchar_t*)GlobalLock(h), 50, text), GlobalUnlock(h);
    CHECK(OpenClipboard(window) && EmptyClipboard() && SetClipboardData(CF_UNICODETEXT, h) && CloseClipboard(), "the clipboard has something else");
}

// The menu of a right click at 300, 300. It is green, and has its one choice, which copies a position, in its upper half.
static bool menu_there() { return at(370, 360) == 0x00FF00; }
static bool menu_gone() { return frame() == D3D_OK && frame() == D3D_OK && !menu_there(); }
static bool click(float x, float y, bool right) { return launcher->mouse(right ? 4 : 1, x, y) & launcher->mouse(right ? 5 : 2, x, y); }
static bool menu_opens() { return click(300, 300, true) && soon(menu_there); }
static bool escape() {
    if (auto* a = Ashita_::self) { Sleep(300); return press(ESCAPE); }
    auto* w = (Windower*)launcher;
    return w->closes() && (w->command("escape"), true);
}

static void test_menu() {
    CHECK(!click(190, 190, true) && !click(420, 80, true) && !asked("OpenMenu"), "without the full map, right clicks are the game's");
    launcher->command("full");
    soon(full_there);
    CHECK(!launcher->mouse(7, 300, 300) && !launcher->mouse(8, 300, 300), "the middle button is the game's");
    CHECK(!launcher->mouse(4, 600, 500) && !launcher->mouse(5, 300, 300) && menu_gone(), "a right press beside the full map is the game's, with its release");
    CHECK(launcher->mouse(4, 300, 300) && launcher->mouse(5, 600, 500) && menu_gone(), "one on it is ours, with its release");
    CHECK(launcher->mouse(6, 300, 300) && launcher->mouse(5, 300, 300) && asked("OpenMenu([") && soon(menu_there), "a right click opens the menu");
    CHECK(click(600, 500, false) && asked("CloseMenu") && menu_gone() && full_there(), "a click beside it closes it, and the game gets nothing of it");
    CHECK(!click(600, 500, false) && menu_opens(), "the next one is the game's");
    CHECK(click(100, 440, true) && menu_gone() && full_there(), "so does a right click");
    CHECK(menu_opens() && escape() && menu_gone() && full_there(), "Escape closes the menu");
    CHECK(escape() && full_gone(), "and then the map");
    launcher->command("full"), soon(full_there);
    launcher->command("pin"), frame(), frame();
    CHECK(menu_opens() && escape() && menu_gone() && full_there() && !escape(), "on a pinned map it is the menu's only");
    launcher->command("pin"), frame(), frame();
    if (auto* a = Ashita_::self) {
        Sleep(300);
        CHECK(menu_opens() && a->xinput(5, 1) && a->xinput(5, 0) && menu_gone() && full_there(), "the gamepad's back button closes it");
        a->blocked = true;
        CHECK(!launcher->mouse(4, 300, 300) && !launcher->mouse(5, 300, 300) && menu_gone(), "a click that somebody else keeps is not ours");
        a->blocked = false;
    }

    set_clipboard(L"mine");
    CHECK(menu_opens() && click(320, 325, false) && asked("Copy(") && menu_gone() && soon([] { return clipboard() == "(H-8)"; }), "a choice copies the position: %s", clipboard().c_str());
    set_clipboard(L"mine");
    menu_opens();
    OpenClipboard(window);
    const double start = seconds();
    const bool ours = click(320, 325, false);
    const double took = seconds() - start;
    CHECK(ours && menu_gone() && took < 0.02, "with the clipboard in use the game goes on: %.2f ms", took * 1000);
    for (int i = 0; i < 40; ++i) frame(), Sleep(5);
    CloseClipboard();
    CHECK(clipboard() == "mine", "and nothing is copied");
    CHECK(menu_opens() && click(320, 325, false) && menu_gone() && soon([] { return clipboard() == "(H-8)"; }), "the next time it is");
    CHECK(menu_opens() && full_there(), "and the menu opens again");
    test_quiet_frames();
    CHECK(menu_there() && escape() && menu_gone() && full_there(), "it was there all the time");
    launcher->command("full");
    CHECK(soon([] { return !full_there() && at(420, 80) != 0x2060A0 && at(420, 80) != WORLD; }) && whole_frames(20) && !full_there() && !spoiled, "nothing was changed on the way");
}

static void test_resets() {
    for (auto [w, h] : {std::pair{1024, 768}, {640, 480}, {800, 600}}) {
        const HRESULT hr = reset(w, h);
        CHECK(SUCCEEDED(hr) && map_comes(), "reset to %dx%d: %08lx, and the map comes back", w, h, hr);
    }
    state.visible = false;
    frame(), frame();
    HRESULT hr = reset(1024, 768);
    CHECK(SUCCEEDED(hr), "reset while the map is hidden: %08lx", hr);
    state.visible = true;
    hr = reset(800, 600);
    CHECK(SUCCEEDED(hr) && map_comes(), "two resets in a row: %08lx", hr);
    launcher->chat.clear();
}

static void test_damaged_lists() {
    const UINT ways = damage(0);
    CHECK(ways > 0, "%u ways to damage a list", ways);
    for (UINT way = 1; way <= ways; ++way) {
        damage(way);
        const HRESULT hr = frame();
        const bool nothing = !map_there() && at(420, 80) == WORLD;
        CHECK(hr == D3D_OK && nothing && map_comes(), "damage %u: nothing is drawn, and the next frame is good", way);
    }
    frame();
    const size_t lines = launcher->chat.size();
    CHECK(launcher->logged("skipped a frame") && lines == 0, "it is in the log, and chat says nothing");
}

static void test_event() {
    BYTE* flag = in_game<BYTE*>("event_flag");
    *flag = 1;
    CHECK(map_gone(), "the map is away while an event runs");
    *flag = 0;
    CHECK(map_comes(), "and comes back after it");
}

// The look of the game's windows: setting 18 of its list, with its number, the smallest and the largest value.
static void test_window_type() {
    typedef int Entry[11];
    const auto list = in_game<Entry*>("settings");
    void** const global = in_game<void**>("settings_global");
    void** const object = (void**)*global;
    int* const it = list[18];
    auto known = [&] { *global = object, object[1] = list, it[1] = 18, it[2] = 3, it[6] = 0, it[7] = 7; };
    auto now = [] { frame(), frame(); return window_type(); };
    CHECK(now() == 0, "the game has no window type yet: the map knows none");
    bool ok = true;
    for (UINT n = 0; n < 8; ++n) known(), it[2] = n, ok &= now() == n + 1;
    CHECK(ok, "each of the eight window types is known at once");
    BYTE* edge = (BYTE*)VirtualAlloc(nullptr, 0x2000, MEM_RESERVE, PAGE_READWRITE);
    VirtualAlloc(edge, 0x1000, MEM_COMMIT, PAGE_READWRITE);
    struct { const char* what; void* list; void* object; int at, value; } const ways[] = {
        {"a value beyond the last", list, object, 2, 8}, {"one below the first", list, object, 2, -1},
        {"the largest number", list, object, 2, 0x7FFFFFFF}, {"another setting", list, object, 1, 17},
        {"another smallest value", list, object, 6, 1}, {"another largest value", list, object, 7, 15},
        {"no object", list, nullptr, 2, 3}, {"no list", nullptr, object, 2, 3},
        {"an object that is nowhere", list, (void*)0x10, 2, 3}, {"one at the end of all memory", list, (void*)~3u, 2, 3},
        {"a list that is nowhere", (void*)0x10, object, 2, 3}, {"one at the end of all memory", (void*)~3u, object, 2, 3},
        {"a list that ends in the middle of the setting", edge + 0x1000 - 18 * 44 - 12, object, 2, 3},
    };
    for (auto& way : ways) {
        known(), it[way.at] = way.value, object[1] = way.list, *global = way.object;
        const UINT is = now();
        known();
        CHECK(is == 0 && now() == 4, "  %s: it is not known, and later it is again: %u", way.what, is);
    }
    VirtualFree(edge, 0, MEM_RELEASE);
}

// The files of the game are where it was loaded from, wherever the program itself is.
static void test_game_file() {
    static char got[5000], want[4000];
    for (int i = 0; i < 4000; ++i) want[i] = char(i * 7);
    char folder[MAX_PATH];
    GetCurrentDirectoryA(MAX_PATH, folder);
    CreateDirectoryA("ROM", nullptr), CreateDirectoryA("ROM\\0", nullptr), CreateDirectoryA("ROM\\0\\15.DAT", nullptr);
    auto put = [&](DWORD size) {
        HANDLE f = CreateFileA("ROM\\0\\14.DAT", GENERIC_WRITE, 0, nullptr, CREATE_ALWAYS, 0, nullptr);
        WriteFile(f, want, size, &size, nullptr), CloseHandle(f);
    };
    put(4000);
    SetCurrentDirectoryA("windower"); // the game's own folder counts, and not this one
    CHECK(game_file("ROM/0/14.DAT", got, 5000) == 4000 && !memcmp(got, want, 4000), "a file of the game is read");
    CHECK(game_file("ROM/0/14.DAT", got, 4000) == 4000, "one that is just as long as it may be");
    CHECK(game_file("ROM/0/14.DAT", got, 3999) == -1, "a longer one is not");
    CHECK(game_file("ROM/0/16.DAT", got, 5000) == -1 && game_file("ROM/0/15.DAT", got, 5000) == -1, "nor one that is missing, nor a folder");
    SetCurrentDirectoryA(folder);
    HANDLE f = CreateFileA("ROM\\0\\14.DAT", GENERIC_READ, 0, nullptr, OPEN_EXISTING, 0, nullptr);
    CHECK(game_file("ROM/0/14.DAT", got, 5000) == -1, "nor one that another program holds");
    CloseHandle(f);
    f = CreateFileA("ROM\\0\\14.DAT", GENERIC_READ, FILE_SHARE_READ, nullptr, OPEN_EXISTING, 0, nullptr);
    CHECK(game_file("ROM/0/14.DAT", got, 5000) == 4000, "but one that the game reads itself");
    CloseHandle(f);
    put(0);
    CHECK(game_file("ROM/0/14.DAT", got, 5000) == 0, "an empty one has nothing in it");
}

// The game's own compass, as the game makes it, at any place of two pages of which each can have a protection of its own.
static BYTE* pages = (BYTE*)VirtualAlloc(nullptr, 0x2000, MEM_RESERVE | MEM_COMMIT, PAGE_READWRITE);
static void** const compass_object = in_game<void**>("compass_object");
static const int COMPASS = 0x3C;
static BYTE* make_compass(int at) {
    DWORD old;
    VirtualAlloc(pages, 0x2000, MEM_COMMIT, PAGE_READWRITE);
    VirtualProtect(pages, 0x2000, PAGE_READWRITE, &old);
    memset(pages, 0xCD, 0x2000);
    BYTE* c = pages + at;
    c[0x0D] = 3;
    *(int*)(c + 0x20) = 0x80;
    *(float*)(c + 0x24) = 1;
    *(short*)(c + 0x28) = 88, *(short*)(c + 0x2A) = 538, *(short*)(c + 0x2C) = 0x2A;
    c[0x2E] = 1, c[0x2F] = 0;
    *(float*)(c + 0x30) = 1, *(float*)(c + 0x34) = 32, *(float*)(c + 0x38) = 16;
    compass_x = (short*)(c + 0x28);
    *compass_object = c;
    return c;
}
static void show_compass(BYTE* c) { *(short*)(c + 0x28) = 88, c[0x0D] = 1; }
static void frames_of(int n) { for (int i = 0; i < n; ++i) frame(); }
// All but the one number is as `make_compass` left it, but for the state.
static bool untouched(BYTE* c) {
    static BYTE before[0x2000];
    memcpy(before, pages, 0x2000);
    const BYTE state = c[0x0D];
    const int at = c - pages;
    make_compass(at);
    c[0x0D] = state;
    memcpy(c + 0x28, before + at + 0x28, 2);
    return !memcmp(before, pages, 0x2000);
}

static void test_hide_compass() {
    launcher->chat.clear();
    BYTE* c = make_compass(0x100);
    frames_of(30);
    CHECK(*compass_x == 88 && untouched(c), "the game's compass is left alone");
    CHECK(can_hide(), "and could be hidden");
    launcher->command("hidecompass");
    frames_of(3);
    CHECK(*compass_x == -2000 && untouched(c), "hidden: one number has changed, and nothing around it");
    bool never = true;
    for (int i = 0; i < 10; ++i) {
        c[0x0D] = 4, frame(), c[0x0D] = 0, frame();
        show_compass(c);
        frame(), never &= drawn_at == -2000;
        c[0x0D] = 3, frame(), never &= drawn_at == -2000;
    }
    CHECK(never, "the game shows it anew: it is away before the interface is drawn");
    scaled = true;
    c[0x0D] = 0, frame(), show_compass(c), frame();
    CHECK(drawn_at == -2000, "the same with a scaled interface");
    scaled = false;
    launcher->command("hide"), frames_of(3);
    CHECK(*compass_x == -2000, "with our map hidden too");
    launcher->command("show");
    launcher->command("hidecompass"), frames_of(3);
    CHECK(*compass_x == 88 && untouched(c), "switched off it is back");

    auto hide = [] { launcher->command("hidecompass"), frames_of(3); return *compass_x == -2000; };
    bool ok = hide();
    launcher->unload(), frame();
    CHECK(ok && *compass_x == 88 && untouched(c), "unloaded: it is back in the next frame");
    load();
    CHECK(map_comes() && *compass_x == 88, "loaded again");
    ok = hide();
    launcher->unload(), load(), frame(), frame(); // no frame between the two
    CHECK(ok && *compass_x == 88, "a quick reload: it is back too");
    CHECK(map_comes(), "  and the map");
    ok = hide();
    ask_panic(10, 0), frame(), frame();
    CHECK(ok && *compass_x == 88 && panicked(), "after an error it is back");
    launcher->command("show"), launcher->chat.clear();
    remove(launcher->log_path());
    CHECK(map_comes(), "  and the map");
    ok = hide();
    Sleep(3200);
    bool still = true;
    stopped = true, frame(), stopped = false, still &= *compass_x == -2000; // the launcher comes after the first frame
    frames_of(3), still &= *compass_x == -2000;
    CHECK(ok && still, "the game stood still for 3 seconds: it stays away");
    stopped = true;
    frames_of(40);
    ok &= *compass_x == -2000;
    Sleep(3200);
    frame();
    CHECK(ok && *compass_x == 88, "the addon was stopped without a word: it is back after 3 seconds");
    stopped = false;
    frames_of(3);
    CHECK(*compass_x == -2000, "  and away again when the addon goes on");

    // The login screen, and another object after it.
    *compass_object = nullptr;
    frames_of(3);
    CHECK(*compass_x == -2000 && untouched(c), "freed by the game: nothing is written there");
    c = make_compass(0x800), c[0x0D] = 0;
    frames_of(3);
    show_compass(c);
    frame();
    CHECK(drawn_at == -2000 && untouched(c), "a new one is hidden");

    // Another addon has another place for it.
    launcher->chat.clear();
    bool theirs = true;
    for (int i = 0; i < 40; ++i) {
        if (i == 20) c[0x0D] = 0;
        if (i == 25) show_compass(c);
        *compass_x = 500;
        frame(), theirs &= *compass_x == 500;
    }
    int lines = 0;
    for (auto& line : launcher->chat) lines += line.find("Another addon") != std::string::npos;
    CHECK(theirs && lines == 1 && can_hide(), "another addon moves it: it wins, and chat says so once: %d", lines);
    launcher->command("hidecompass"), frames_of(2);
    CHECK(*compass_x == 500, "  and nothing is given back");

    // Memory that is not as it should be. Every time the game goes on, the switch is not available and chat says it once.
    struct { const char* what; int at; void (*spoil)(BYTE*); bool readable; } const ways[] = {
        {"a page that can only be read", 0x100, [](BYTE*) { DWORD old; VirtualProtect(pages, 0x1000, PAGE_READONLY, &old); }, true},
        {"a page that nobody can read", 0x100, [](BYTE*) { DWORD old; VirtualProtect(pages, 0x1000, PAGE_NOACCESS, &old); }, false},
        {"a page with a guard", 0x100, [](BYTE*) { DWORD old; VirtualProtect(pages, 0x1000, PAGE_READWRITE | PAGE_GUARD, &old); }, false},
        {"an object that ends in a page that can only be read", 0x1000 - 0x2C, [](BYTE*) { DWORD old; VirtualProtect(pages + 0x1000, 0x1000, PAGE_READONLY, &old); }, true},
        {"an object that ends in a page that is not there", 0x1000 - 0x2C, [](BYTE*) { VirtualFree(pages + 0x1000, 0x1000, MEM_DECOMMIT); }, true},
        {"a pointer to nowhere", 0x100, [](BYTE*) { *compass_object = (void*)0x10; }, true},
        {"a pointer into the game's code", 0x100, [](BYTE*) { *compass_object = (void*)in_game<void*>("present"); }, true},
        {"an object with other numbers", 0x100, [](BYTE* c) { c[0x2C] = 0x2B; }, true},
        {"an object that was overwritten", 0x100, [](BYTE* c) { memset(c, 0xDD, 0x28); }, true},
    };
    for (auto& way : ways) for (bool before : {true, false}) {
        launcher->chat.clear();
        c = make_compass(way.at);
        compass_x = nullptr;
        if (!before) {
            launcher->command("hidecompass"), frames_of(3);
            if (*(short*)(c + 0x28) != -2000) CHECK(false, "%s: could not hide it first", way.what);
        }
        way.spoil(c);
        if (before) launcher->command("hidecompass");
        else if (way.readable) { // the game shows it anew, if its page allows that
            DWORD old;
            if (VirtualProtect(pages, 0x1000, PAGE_READWRITE, &old)) show_compass(c), VirtualProtect(pages, 0x1000, old, &old);
        }
        const HRESULT hr = frame();
        frames_of(20);
        const bool can = can_hide();
        int lines = 0;
        for (auto& line : launcher->chat) lines += line.find("does not hide the game's compass") != std::string::npos;
        short x = 88;
        DWORD old;
        if (way.at + COMPASS <= 0x1000) VirtualProtect(pages, 0x1000, PAGE_READWRITE, &old), x = *(short*)(c + 0x28);
        else if (way.at + 0x2A <= 0x1000) x = *(short*)(c + 0x28);
        // What was hidden before and cannot be reached any more stays as it is.
        const bool right = before || way.readable ? x == 88 : x == -2000;
        CHECK(SUCCEEDED(hr) && lines == 1 && !can && right, "%s%s: nothing is written, and chat says so once (%d, %d)", way.what, before ? "" : ", after it was hidden", lines, x);
        make_compass(0x100);
        launcher->command("hidecompass"), frames_of(3);
        if (!can_hide() || *compass_x != 88) CHECK(false, "%s: switched off it can be tried again", way.what);
    }
    compass_x = nullptr, *compass_object = nullptr;
    frames_of(3);
    launcher->chat.clear();
    CHECK(map_comes(), "and the map has worked all the time");
    launcher->command("rotate"); // a new start turns it
}

// In the order of `Entry` in guard.rs.
enum Entry { Load, Start, Stop, Update, Mouse, Keys, Pad, Command, Chat, SetTarget, Draw, EndScene, Present, Reset, Tiles, Packets, Typing };
static const char* NAMES[] = {"Load", "Start", "Stop", "State", "Mouse", "Keys", "Pad", "Command", "Chat", "SetRenderTarget", "Draw", "EndScene", "Present", "Reset", "Tiles", "Packets", "Typing"};

static void test_panic(Entry entry, UINT kind) {
    launcher->chat.clear();
    same_states = true;
    HRESULT hr = D3D_OK;
    ask_panic(entry, kind);
    if (entry == Mouse) launcher->mouse(0, 5, 5);
    if (entry == Keys) {
        if (auto* a = Ashita_::self) a->key(ESCAPE, Down), a->key(ESCAPE, Up);
        else ((Windower*)launcher)->opens();
    }
    if (entry == Pad) Ashita_::self->xinput(5, 1), Ashita_::self->xinput(5, 0);
    if (entry == Command) launcher->command("in");
    if (entry == Packets) launcher->packet(false, 0x0B, Bytes(28));
    if (entry == Typing) {
        begin_to_type();
        CHECK(tap(M) > 0 && tap(M) == GAMES, "panic %u in Typing: the game gets its keys", kind);
    }
    if (entry == Reset) hr = reset(kind == 1 ? 1024 : 800, kind == 1 ? 768 : 600);
    if (entry == EndScene) interface_there = false;
    if (entry == Load || entry == Start || entry == Stop) {
        launcher->unload();
        load();
        if (entry == Load) {
            CHECK(panicked(), "panic %u in Load: the launcher gets no module", kind);
            load();
        }
    }
    const bool happened = soon([] { return panicked(); });
    interface_there = true;
    if (entry == Load || entry == Stop) { // the new start is not touched by it
        CHECK(happened && SUCCEEDED(hr) && map_comes(), "panic %u in %s: loading again works", kind, NAMES[entry]);
        launcher->command("rotate");
        return;
    }
    const bool gone = map_gone(5);
    char reason[60];
    sprintf_s(reason, "error in %s: %s", NAMES[entry], kind == 0 ? "asked for" : kind == 1 ? "index out" : "attempt to subtract");
    // On Ashita the panic comes with somebody else's command, and ours then says that the map is off.
    const size_t lines = launcher->chat.size();
    CHECK(launcher->said("turned itself off after an error") && lines == (entry == Command && launcher == Ashita_::self ? 2 : 1) && launcher->logged(reason), "panic %u in %s: one line in chat, the rest in the log", kind, NAMES[entry]);
    CHECK(happened && SUCCEEDED(hr) && gone && same_states, "panic %u in %s: the game goes on, the map is off",
          kind, NAMES[entry]);
    CHECK(soon([] { return threads() == 0; }), "  its thread ends");
    hr = reset(1024, 768);
    HRESULT again = reset(800, 600);
    CHECK(SUCCEEDED(hr) && SUCCEEDED(again), "  nothing of ours is left on the device: reset gives %08lx", hr);
    launcher->command("show");
    CHECK(map_comes() && threads() == 1, "  \"show\" brings it back");
    launcher->command("rotate");
}

static HRESULT(__stdcall* next)(IDirect3DDevice8*, const RECT*, const RECT*, HWND, const RGNDATA*);
static int seen = 0;
static HRESULT __stdcall foreign(IDirect3DDevice8* d, const RECT* a, const RECT* b, HWND w, const RGNDATA* r) { ++seen; return next(d, a, b, w, r); }

// An addon that was there before us goes, and puts back the Present that it found. Ours never runs again, and no reload helps. The
// other places of the table are still ours. Ashita calls us itself.
static void test_removed() {
    void* ours = front_table[15];
    const auto stand = [](double time) { for (const double start = seconds(); seconds() - start < time;) frame(), Sleep(5); };
    const auto told = [] { int n = 0; for (auto& line : launcher->chat) n += line.find("Another addon has removed") != std::string::npos; return n; };
    launcher->chat.clear();
    front_table[15] = games_present;
    state.visible = false;
    stand(5.5);
    CHECK(told() == 0, "no Present comes while nobody is in the world: not a word");
    state.visible = true;
    stand(4);
    CHECK(told() == 0, "nor for a moment");
    stand(2.5);
    CHECK(told() == 1 && launcher->logged("the hook of Present is out"), "another addon took our Present out: chat says it");
    stand(1);
    CHECK(told() == 1, "once");
    front_table[15] = ours;
    CHECK(map_comes(), "with it the map is back");
}

static void test_unload() {
    next = (decltype(next))front_table[15]; // another addon hooks Present after us
    front_table[15] = (void*)foreign;
    launcher->unload();
    CHECK(map_gone(5) && seen == 5, "unloaded under somebody else's hook: the game goes on");
    CHECK(GetModuleHandleA("remapster.dll") != nullptr, "the DLL stays");
    CHECK(soon([] { return threads() == 0; }), "its thread ends");
    HRESULT hr = reset(1024, 768);
    CHECK(SUCCEEDED(hr), "nothing of ours is left on the device: reset gives %08lx", hr);
    load();
    CHECK(map_comes(), "loaded again");
    for (int i = 0; i < 20; ++i) { // at any moment of the start, most of them while tiles are drawn
        for (int n = 0; n < i; ++n) frame();
        launcher->unload();
        if (i % 2) frame();
        load();
    }
    CHECK(map_comes() && soon([] { return threads() == 1; }), "20 more unloads and loads, and one thread is left");
    launcher->unload();
    frame();
    hr = reset(800, 600);
    CHECK(SUCCEEDED(hr) && map_gone(), "unloaded");
    load();
    CHECK(map_comes(), "loaded");
}

static void test_memory() {
    launcher->chat.clear();
    std::vector<void*> taken;
    while (void* p = VirtualAlloc(nullptr, 32 << 20, MEM_RESERVE, PAGE_NOACCESS)) taken.push_back(p);
    HRESULT hr = reset(1024, 768); // so that it needs every tile again
    const bool said = soon([] { return launcher->said("short of memory"); }); // its thread has the lowest priority
    CHECK(SUCCEEDED(hr) && said && !map_there(), "no room for tiles: none are drawn, and chat says so");
    for (void* p : taken) VirtualFree(p, 0, MEM_RELEASE);
    CHECK(map_comes(), "they come when there is room");
}

// Alt alone opens the window's own menu, which would wait here for the player. A letter with Alt asks for it too, but finds none.
static LRESULT __stdcall window_procedure(HWND w, UINT message, WPARAM a, LPARAM b) {
    if (message == WM_KEYDOWN || message == WM_SYSKEYDOWN || message == WM_CHAR) ++window_keys;
    if (message == WM_SYSCOMMAND && (a & 0xFFF0) == SC_KEYMENU) {
        system_menus += b == 0;
        return 0;
    }
    return DefWindowProcA(w, message, a, b);
}

static void finish() {
    printf("%d failures\n", failures);
    fflush(stdout);
    TerminateProcess(GetCurrentProcess(), failures != 0); // as the game: no unloading of what is pinned
}

// A version of the game that has its characters elsewhere, or a table of another length.
static void test_unknown_game() {
    add_people();
    bool never = true;
    const bool comes = map_comes();
    for (int i = 0; i < 100; ++i) frame(), never &= crowd().empty();
    CHECK(comes && never, "a game that the map does not know: no dots, and the map works");
    float s[21];
    snapshot(s);
    CHECK(s[10] == -1, "and no target");
    state.map = 5, set_map(5);
    frame(), frame();
    snapshot(s);
    CHECK(s[2] == 5, "the launcher's number of the map counts then: %g", s[2]);
    if (dynamic_cast<Windower*>(launcher)) CHECK(s[11] == 100 && s[12] == 2 && s[13] == 1, "and its time: minute %g, day %g, moon %g", s[11], s[12], s[13]);
    state.map = 1, set_map(1);
    const auto it = in_game<int(*)[11]>("settings")[18];
    it[1] = 18, it[2] = 3, it[7] = 7, frame(), frame();
    CHECK(window_type() == 0, "nor the type of the game's windows");
    int lines = 0;
    for (auto& line : launcher->chat) lines += line.find("no dots") != std::string::npos;
    CHECK(lines == 1, "chat says it once: %d", lines);
    lines = 0;
    for (auto& line : launcher->chat) lines += line.find("no widescan") != std::string::npos;
    CHECK(lines == 1 && !can_scan(), "nor a widescan, which it says once too: %d", lines);
    lines = 0;
    for (auto& line : launcher->chat) lines += line.find("no lifts") != std::string::npos || line.find("no ships") != std::string::npos;
    Lift lift;
    Ship ship;
    add_lift(), add_ship(), frames_of(60);
    CHECK(lines == 2 && lifts_seen(lift) + ships_seen(ship) == 0, "nor lifts and ships, each also said once: %d", lines);
    BYTE* c = make_compass(0x100);
    launcher->chat.clear(), frames_of(3);
    CHECK(!can_hide() && launcher->chat.empty(), "nor can the game's compass be hidden");
    launcher->command("hidecompass"), frames_of(20);
    lines = 0;
    for (auto& line : launcher->chat) lines += line.find("cannot hide the game's compass") != std::string::npos;
    CHECK(lines == 1 && *compass_x == 88 && untouched(c), "which chat says once when somebody wants it: %d", lines);
    finish();
}

int main(int argc, char** argv) {
    WNDCLASSA wc{};
    wc.lpfnWndProc = window_procedure;
    wc.lpszClassName = "standin";
    RegisterClassA(&wc);
    window = CreateWindowA("standin", "standin", WS_OVERLAPPEDWINDOW | WS_VISIBLE, 0, 0, 1000, 700, nullptr, nullptr, nullptr, nullptr);
    SetForegroundWindow(window);
    POINT middle = {400, 300}; // clicks must not hit the window's border
    ClientToScreen(window, &middle);
    SetCursorPos(middle.x, middle.y);
    IDirect3D8* d3d = Direct3DCreate8(D3D_SDK_VERSION);
    D3DDISPLAYMODE mode;
    d3d->GetAdapterDisplayMode(0, &mode);
    pp.BackBufferWidth = 800, pp.BackBufferHeight = 600, pp.BackBufferFormat = mode.Format, pp.BackBufferCount = 1;
    pp.SwapEffect = D3DSWAPEFFECT_COPY, pp.hDeviceWindow = window, pp.Windowed = TRUE;
    pp.EnableAutoDepthStencil = TRUE, pp.AutoDepthStencilFormat = D3DFMT_D24S8;
    HRESULT hr = d3d->CreateDevice(0, D3DDEVTYPE_HAL, window, D3DCREATE_HARDWARE_VERTEXPROCESSING, &pp, &real);
    if (FAILED(hr)) { printf("FAIL  no device: %08lx\n", hr); return 1; }
    make_front();
    front_table[20] = (void*)create_texture;
    make(true);
    auto set_device = in_game<void (*)(void*)>("set_device");
    set_map(1);
    // Day 30 of the game: Lightsday, and 71 percent of the moon are lit.
    *in_game<unsigned*>("ahead") = 30 * 3456 + 754 * 12 / 5 + 1 - 1000;
    *in_game<unsigned short*>("weather") = 7;
    const bool unknown = argc > 2 && !strcmp(argv[2], "unknown");
    if (unknown) in_game<void (*)()>("change_game")();

    make_keyboard();
    const bool windower = argc > 1 && !strcmp(argv[1], "windower");
    if (windower) {
        launcher = new Windower;
        load();
        CHECK(map_gone(), "no device yet: nothing happens");
        set_device(dev);
    } else {
        auto* a = new Ashita_;
        a->wrap();
        launcher = a;
        SetWindowsHookExA(WH_KEYBOARD, Ashita_::hook, nullptr, GetCurrentThreadId());
        load();
    }

    if (unknown) test_unknown_game();
    test_picture();
    CHECK(launcher->console.size() == 1 && launcher->console[0] == "standin_console", "a line for the console gets there, and not into chat");
    for (auto& line : launcher->chat) CHECK(line.find("standin_console") == std::string::npos, "no line for the console in chat");
    test_compass();
    test_cursor();
    test_state();
    test_mouse();
    test_quiet_frames();
    test_commands();
    test_map_and_time();
    test_people();
    test_doors();
    test_lifts();
    test_ships();
    test_target();
    test_event();
    test_hide_compass();
    test_window_type();
    test_game_file();
    test_a_full_town();
    test_packets();
    if (windower) test_binds(*(Windower*)launcher);
    else test_keys(*Ashita_::self), test_pads(*Ashita_::self);
    use_keyboard();
    test_typing();
    test_menu();
    test_full_map();
    test_resets();
    CHECK(same_states, "the device's states are as before after every draw");
    test_damaged_lists();
    test_memory();
    for (int entry = Load; entry <= Typing; ++entry) for (UINT kind = 0; kind < 3; ++kind) if (entry != Pad || !windower) test_panic(Entry(entry), kind);
    if (windower) test_removed();
    test_unload();
    for (int i = 0; i < 400; ++i) frame();
    launcher->chat.clear();
    launcher->command("stats");
    frame(), frame();
    CHECK(launcher->chat.size() == 5, "stats");
    for (auto& line : launcher->chat) printf("      %s\n", line.c_str());
    finish();
}
