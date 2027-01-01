// The two modules that the DLL looks for in the game's process: LuaCore.dll with the functions of Lua's C API that it uses, and
// FFXiMain.dll with the code that its signatures find.
#include "fake.h"
#include <windows.h>
#include <cstring>
#define EXPORT extern "C" __declspec(dllexport)

#ifdef LUA
static Value& push(FakeLua* l) { return l->stack[l->top++] = Value{}; }
static Value none;
static Value& at(FakeLua* l, int i) {
    int n = i > 0 ? i - 1 : l->top + i;
    return n >= 0 && n < l->top ? l->stack[n] : none;
}
EXPORT void lua_createtable(FakeLua* l, int, int) { push(l).kind = Value::Table; l->count = 0; }
EXPORT void lua_pushcclosure(FakeLua* l, LuaFunction f, int) { Value& v = push(l); v.kind = Value::Function; v.function = f; }
EXPORT void lua_setfield(FakeLua* l, int i, const char* name) {
    if (at(l, i).kind != Value::Table) __debugbreak();
    strcpy_s(l->fields[l->count].name, name);
    l->fields[l->count++].value = l->stack[--l->top];
}
EXPORT void lua_pushlstring(FakeLua* l, const char* s, size_t n) {
    Value& v = push(l);
    v.kind = Value::Text;
    v.length = n;
    memcpy(v.text, s, n);
}
EXPORT void lua_pushboolean(FakeLua* l, int b) { Value& v = push(l); v.kind = Value::Bool; v.number = b; }
EXPORT int lua_toboolean(FakeLua* l, int i) { Value& v = at(l, i); return v.kind != Value::Nil && (v.kind != Value::Bool || v.number); }
EXPORT int lua_isnumber(FakeLua* l, int i) { return at(l, i).kind == Value::Number; }
EXPORT double lua_tonumber(FakeLua* l, int i) { Value& v = at(l, i); return v.kind == Value::Number ? v.number : 0; }
EXPORT const char* lua_tolstring(FakeLua* l, int i, size_t* n) {
    Value& v = at(l, i);
    if (n) *n = v.length;
    return v.kind == Value::Text ? v.text : nullptr;
}
#else
#define B(x) __asm _emit 0x##x
static void* direct3d[3];
static void** direct3d_global;
EXPORT void set_device(void* d) { direct3d[2] = d; direct3d_global = d ? direct3d : nullptr; }

EXPORT __declspec(naked) void present() {
    __asm { B(56) B(57) B(8B) B(F9) B(BE) B(64) B(00) B(00) B(00) B(8B) B(47) B(08) B(6A) B(00) B(6A) B(00) B(6A) B(00) B(8B)
            B(08) B(6A) B(00) B(50) B(4E) B(FF) B(51) B(3C) }
}
EXPORT __declspec(naked) void load_and_jump() { __asm { mov ecx, direct3d_global } __asm { jmp present } }

// The map object holds the number to answer with, and gets the three arguments. High up there is another map. The real function
// takes about 5 microseconds, so this one can wait as long.
struct Maps { int map; float asked[3]; int calls; bool slow; };
static Maps maps;
static void* maps_global;
EXPORT Maps* set_map(int map) { maps.map = map; maps_global = map < 0 ? nullptr : &maps; return &maps; }
static int __cdecl answer(Maps* m, float x, float y, float z) {
    m->asked[0] = x, m->asked[1] = y, m->asked[2] = z, ++m->calls;
    LARGE_INTEGER per_second, start, now;
    QueryPerformanceFrequency(&per_second), QueryPerformanceCounter(&start);
    do QueryPerformanceCounter(&now); while (m->slow && (now.QuadPart - start.QuadPart) * 200000 < per_second.QuadPart);
    return y < -100 ? 9 : m->map;
}

EXPORT __declspec(naked) void map_at() {
    __asm { B(8B) B(54) B(24) B(08) B(56) B(8D) B(44) B(24) B(10) B(8B) B(F1) }
    __asm {
        push [esp + 16]
        push [esp + 16]
        push [esp + 16]
        push esi
        call answer
        add esp, 16
        pop esi
        ret 12
    }
}
EXPORT __declspec(naked) void ask_for_map() {
    __asm { B(8B) B(74) B(24) B(14) B(8B) B(44) B(24) B(10) B(8B) B(7C) B(24) B(0C) }
    __asm { mov ecx, maps_global }
    __asm { push esi }
    __asm { push eax }
    __asm { push edi }
    __asm { call map_at }
}

// The time: the game's own clock, and how far the server is ahead of it. The weather: 16 bits. The second function and the code
// that reads the weather never run.
extern "C" {
__declspec(dllexport) unsigned ahead;
__declspec(dllexport) unsigned short weather;
unsigned __cdecl game_clock() { return 1000; }
}
__asm__(R"(
    .text
    .byte 0xE8
    .long _game_clock - . - 4
    .byte 0x03, 0x05
    .long _ahead
    .byte 0xC3, 0x90, 0x90, 0x90, 0x90, 0x83, 0xEC, 0x08, 0xE8, 0x00, 0x00, 0x00, 0x00, 0xC3
    .byte 0x66, 0xA1
    .long _weather
    .byte 0x66, 0x3D, 0x04, 0x00, 0x72, 0x7E, 0x66, 0x3D, 0x14, 0x00, 0x73, 0x78, 0xC3
)");

// Whether an event of the character's own runs: a flag, a script, and two numbers that agree. Nothing runs this code.
extern "C" {
__declspec(dllexport) BYTE event_flag;
__declspec(dllexport) void* event_script;
__declspec(dllexport) unsigned short event_number[2];
}
__asm__(R"(
    .text
    .byte 0xA0
    .long _event_flag
    .byte 0x84, 0xC0, 0x74, 0x1A, 0xA1
    .long _event_script
    .byte 0x85, 0xC0, 0x74, 0x11, 0x66, 0xA1
    .long _event_number
    .byte 0x66, 0x3B, 0x05
    .long _event_number + 2
    .byte 0x0F, 0x94, 0xC0, 0xC3, 0x32, 0xC0, 0xC3
)");

// The game's list of maps, with an end, and something behind it that is not in it. The code that looks there, and the one that asks
// whether an actor stands on something that moves. Nothing runs either.
#pragma pack(push, 1)
struct Listed { short zone; char map; BYTE a, b, used; BYTE rest[8]; };
#pragma pack(pop)
extern "C" {
__declspec(dllexport) Listed listed[] = {{245, 1, 0, 0, 1}, {245, 0, 0, 0, 1}, {100, 3, 0, 0, 1}, {111, 7, 0, 0, 1}, {}, {102, 1, 0, 0, 1}};
}
__asm__(R"(
    .text
    .byte 0x8A, 0x0D
    .long _listed + 5
    .byte 0x53, 0x33, 0xC0, 0x56, 0x84, 0xC9, 0x57, 0x74, 0x3A, 0x8A, 0x54, 0x24, 0x18, 0x8B, 0x74, 0x24, 0x14, 0x8B, 0x7C, 0x24, 0x10, 0xB9
    .long _listed
    .byte 0x84, 0xD2, 0x74, 0x07, 0x8A, 0x59, 0x03, 0x84, 0xDB, 0x74, 0x13, 0x0F, 0xBF, 0x19, 0x3B, 0xDF, 0x75, 0x0C, 0x84, 0xD2, 0x75, 0x16
    .byte 0x0F, 0xBE, 0x59, 0x02, 0x3B, 0xDE, 0x74, 0x0E, 0x8A, 0x59, 0x13, 0x83, 0xC1, 0x0E, 0x40, 0x84, 0xDB, 0x75, 0xD7, 0xC3
    .globl _moved
_moved:
    .byte 0x8A, 0x81, 0xE2, 0x05, 0x00, 0x00, 0xC3
)");
extern "C" BYTE moved[];

// What goes on: an object with bits, 0x100 of them for a Mog House, and the function that gives them. Nothing runs it.
static BYTE game_state[0x3C410];
extern "C" {
__declspec(dllexport) void* state_object = game_state;
}
EXPORT void set_mog_house(bool in) { *(unsigned*)(game_state + 0x3C40C) = in ? 0x103 : 3; }
__asm__(R"(
    .text
    .byte 0xA1
    .long _state_object
    .byte 0x85, 0xC0, 0x75, 0x01, 0xC3, 0x8B, 0x80, 0x0C, 0xC4, 0x03, 0x00, 0xC3
)");

// The names of all in the zone: how many, a pointer to them, and the code that looks there. Nothing runs it.
struct Named { char name[28]; unsigned number; };
static Named names_of_zone[] = {{"Somebody far away", 0x10F5018}, {"Goblin Bounty Hunter", 0x10F5001}, {"beyond the end", 0x10F5015}};
extern "C" {
__declspec(dllexport) int name_count = 2;
__declspec(dllexport) void* name_list = names_of_zone;
}
__asm__(R"(
    .text
    .byte 0x53, 0x56, 0x8B, 0x35
    .long _name_count
    .byte 0x33, 0xC0, 0x85, 0xF6, 0x57, 0x7E, 0x27, 0x8B, 0x3D
    .long _name_list
    .byte 0x8B, 0x54, 0x24, 0x10, 0x81, 0xE2, 0xFF, 0x03, 0x00, 0x00, 0x8D, 0x4F, 0x1C, 0x8B, 0x19, 0x81, 0xE3, 0xFF, 0x03, 0x00, 0x00
    .byte 0x3B, 0xDA, 0x74, 0x0E, 0x40, 0x83, 0xC1, 0x20, 0x3B, 0xC6, 0x7C, 0xEC, 0xC3
)");

// The characters: the player's index, the table and the target object, where the game's code says. Nothing runs this code. It is
// written in bytes so that every distance has four of them.
extern "C" {
__declspec(dllexport) short me;
__declspec(dllexport) void* table[0x900];
__declspec(dllexport) void* target_object;
}
__asm__(R"(
    .text
next:
    .byte 0x40, 0x3D, 0x00, 0x09, 0x00, 0x00, 0x7C, 0x00
_compass:
    .byte 0x0F, 0xBF, 0x0D
    .long _me
    .byte 0x3B, 0xC1, 0x0F, 0x84
    .long next - . - 4
    .byte 0x8B, 0x2C, 0x85
    .long _table
    .byte 0x85, 0xED, 0x89, 0x6C, 0x24, 0x2C, 0x0F, 0x84
    .long next - . - 4
    .byte 0x6A, 0x00, 0x8B, 0xCD, 0xE8
    .long rule - . - 4
    .byte 0x84, 0xC0, 0x0F, 0x84
    .long next - . - 4
    .byte 0x8B, 0x85, 0xA0, 0x00, 0x00, 0x00, 0x85, 0xC0, 0x74, 0x1F, 0x8A, 0x88, 0xB2, 0x00, 0x00, 0x00, 0x84, 0xC9, 0x0F, 0x88
    .long next - . - 4
    .byte 0x85, 0xC0, 0x74, 0x0D, 0xF6, 0x80, 0xB3, 0x00, 0x00, 0x00, 0x01, 0x0F, 0x85
    .long next - . - 4
    .byte 0x8B, 0x9D, 0xD0, 0x01, 0x00, 0x00, 0x85, 0xDB, 0x0F, 0x84
    .long next - . - 4
    .byte 0xD9, 0x45, 0x04, 0xD9, 0x45, 0x08, 0xD9, 0x45, 0x0C, 0xC3
rule:
    .byte 0x8A, 0x81, 0xEE, 0x00, 0x00, 0x00, 0x53, 0x84, 0xC0, 0x56, 0x74, 0x1B, 0xC3
    .byte 0x8B, 0x0D
    .long _target_object
    .byte 0xE8
    .long its_character - . - 4
    .byte 0x8B, 0xF8, 0x85, 0xFF, 0x0F, 0x84
    .long next - . - 4
    .byte 0x8B, 0x97, 0x28, 0x01, 0x00, 0x00, 0xC1, 0xEA, 0x03, 0x80, 0xE2, 0x01, 0xC3
its_character:
    .byte 0x8B, 0x41, 0x08, 0xC3
    .byte 0x56, 0x8B, 0xF1, 0x80, 0x7E, 0x52, 0x01, 0x75, 0x20, 0x57, 0x8D, 0x7E, 0x28, 0x8B, 0xCF, 0xE8
    .long is_active - . - 4
    .byte 0xC3
is_active:
    .byte 0x8A, 0x41, 0x20, 0x84, 0xC0, 0x75, 0x00, 0xC3
)");
// The game's own compass: the global with the pointer to it, and the three pieces of code that show where that is and what it has.
// Nothing runs them. The stand-in game makes the object.
extern "C" {
__declspec(dllexport) void* compass_object;
}
__asm__(R"(
    .text
    .globl _draw_compass
_draw_compass:
    .byte 0x8B, 0x0D
    .long _compass_object
    .byte 0x85, 0xC9, 0x74, 0x1E, 0xE8, 0x11, 0x11, 0x11, 0x11, 0xB9, 0x11, 0x11, 0x11, 0x11, 0xE8, 0x11, 0x11, 0x11, 0x11, 0x3C, 0x01, 0x74, 0x0B, 0x8B, 0x0D
    .long _compass_object
    .byte 0xE9, 0x11, 0x11, 0x11, 0x11, 0xC3
    .byte 0xA1
    .long _compass_object
    .byte 0x85, 0xC0, 0x74, 0x09, 0x66, 0x8B, 0x4C, 0x24, 0x04, 0x66, 0x89, 0x48, 0x28, 0xC3
    .byte 0x88, 0x50, 0x0D, 0x89, 0x50, 0x20, 0x89, 0x50, 0x24, 0x66, 0xC7, 0x40, 0x28, 0x58, 0x00, 0x66, 0x89, 0x50, 0x2A, 0x66, 0xC7, 0x40, 0x2C, 0x2A, 0x00, 0xC6, 0x40, 0x2E, 0x01, 0xC7, 0x40, 0x30, 0x00, 0x00, 0x80, 0x3F, 0xC7, 0x40, 0x34, 0x00, 0x00, 0x00, 0x42, 0xC7, 0x40, 0x38, 0x00, 0x00, 0x80, 0x41
    .byte 0xC3
)");
extern "C" BYTE draw_compass[];
extern "C" BYTE compass[];
// The game's settings: an object with a list, 44 bytes for each, and the functions that look there. Nothing runs them.
extern "C" {
__declspec(dllexport) int settings[64][11];
struct { void* other; void* list; } settings_object = {nullptr, settings};
__declspec(dllexport) void* settings_global = &settings_object;
}
__asm__(R"(
    .text
_its_entry:
    .byte 0x8B, 0x49, 0x04, 0x85, 0xC9, 0x74, 0x10, 0x8B, 0x44, 0x24, 0x04, 0x8D, 0x14, 0x80, 0x8D, 0x04, 0x50, 0x8D, 0x04, 0x81, 0xC2, 0x04, 0x00
    .byte 0x33, 0xC0, 0xC2, 0x04, 0x00
    .byte 0x8B, 0x0D
    .long _settings_global
    .byte 0x85, 0xC9, 0x74, 0x0B, 0x8B, 0x44, 0x24, 0x04, 0x50, 0xE8, 0x11, 0x11, 0x11, 0x11, 0xC3, 0x83, 0xC8, 0xFF, 0xC3
    .byte 0x8B, 0x0D
    .long _settings_global
    .byte 0x85, 0xC9, 0x74, 0x0B, 0x8B, 0x44, 0x24, 0x04, 0x50, 0xE8, 0x22, 0x22, 0x22, 0x22, 0xC3, 0x83, 0xC8, 0xFF, 0xC3
)");
extern "C" BYTE its_entry[];
// The code that shows what the objects of a lift and a ship begin with, and the places in them. Nothing runs it.
extern "C" {
__declspec(dllexport) void* lift_class[2];
__declspec(dllexport) void* ship_class[2];
}
__asm__(R"(
    .text
    .globl _makes_lift
_makes_lift:
    .byte 0x33, 0xC0, 0x68, 0x00, 0x00, 0x80, 0x3F, 0x8B, 0xCE, 0xC7, 0x06
    .long _lift_class
    .byte 0x89, 0x86, 0xC4, 0x05, 0x00, 0x00, 0x88, 0x86, 0xCC, 0x05, 0x00, 0x00, 0x89, 0x86, 0xC8, 0x05, 0x00, 0x00, 0x89, 0x86, 0xF0, 0x05, 0x00, 0x00, 0xC3
    .byte 0x8B, 0x44, 0x24, 0x04, 0xD9, 0x84, 0x81, 0xD0, 0x05, 0x00, 0x00, 0xC2, 0x04, 0x00, 0x90, 0x90, 0xD9, 0x81, 0xEC, 0x05, 0x00, 0x00, 0xC3
    .globl _makes_ship
_makes_ship:
    .byte 0x8B, 0xF1, 0xE8, 0x11, 0x11, 0x11, 0x11, 0x8D, 0x8E, 0x7C, 0x07, 0x00, 0x00, 0xE8, 0x11, 0x11, 0x11, 0x11, 0x8B, 0x44, 0x24, 0x08, 0x8B, 0xCE, 0x50, 0xC7, 0x06
    .long _ship_class
    .byte 0xC7, 0x86, 0xC4, 0x05, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0xC3
    .byte 0x8D, 0x81, 0x34, 0x07, 0x00, 0x00, 0xC3, 0x90, 0x90, 0x90, 0x90, 0x90, 0x90, 0x90, 0x90, 0x90, 0x8D, 0x81, 0x44, 0x07, 0x00, 0x00, 0xC3
)");
extern "C" BYTE makes_lift[], makes_ship[];
// Another version of the game: the table has another length.
EXPORT void change_game() {
    DWORD old;
    BYTE* length = compass - 5;
    VirtualProtect(length, 1, PAGE_EXECUTE_READWRITE, &old);
    *length = 1;
    VirtualProtect(moved, 1, PAGE_EXECUTE_READWRITE, &old);
    *moved = 0x90;
    VirtualProtect(draw_compass, 1, PAGE_EXECUTE_READWRITE, &old);
    *draw_compass = 0x90;
    VirtualProtect(its_entry, 1, PAGE_EXECUTE_READWRITE, &old);
    *its_entry = 0x90;
    BYTE* const both[] = {makes_lift, makes_ship};
    for (BYTE* makes : both) VirtualProtect(makes, 1, PAGE_EXECUTE_READWRITE, &old), *makes = 0x90;
}
#endif
