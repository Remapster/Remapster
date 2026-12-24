// A Lua state with just enough in it for a module's functions: one table, and the arguments and results of a call.
#pragma once
#include <cstddef>
struct FakeLua;
using LuaFunction = int(__cdecl*)(FakeLua*);
struct Value {
    enum { Nil, Bool, Number, Text, Function, Table } kind = Nil;
    double number = 0; // also a Bool
    LuaFunction function = nullptr;
    size_t length = 0;
    char text[1100] = {};
};
struct FakeLua {
    Value stack[24];
    int top = 0;
    struct { char name[32]; Value value; } fields[16];
    int count = 0;
};
