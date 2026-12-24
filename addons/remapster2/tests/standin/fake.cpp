// The two modules that the DLL looks for in the game's process: LuaCore.dll with the functions of Lua's C API that it uses, and
// FFXiMain.dll with the code that its signatures find.
#include "fake.h"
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

// The map object holds the number to answer with, and gets the three arguments.
static struct { int map; float asked[3]; } maps;
static void* maps_global;
EXPORT void* set_map(int map) { maps.map = map; maps_global = map < 0 ? nullptr : &maps; return maps.asked; }

EXPORT __declspec(naked) void map_at() {
    __asm { B(8B) B(54) B(24) B(08) B(56) B(8D) B(44) B(24) B(10) B(8B) B(F1) }
    __asm {
        mov eax, [esp + 8]
        mov [esi + 4], eax
        mov eax, [esp + 12]
        mov [esi + 8], eax
        mov eax, [esp + 16]
        mov [esi + 12], eax
        mov eax, [esi]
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
#endif
