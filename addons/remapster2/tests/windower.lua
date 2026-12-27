-- Runs windower/remapster2.lua with a made-up Windower and DLL: `lua5.1 tests/windower.lua`, from addons/remapster2.
local events, chat, calls, handlers = {}, {}, {}, {}
local game = {
    info = { logged_in = true, zone = 245, menu_open = false, time = 754, day = 6, moon = 95, moon_phase = 5, weather = 7 },
    me = { x = 1, y = 2, z = -3, facing = 0.5, status = 0, name = 'Tester' },
    map = 1,
    player = { main_job_id = 11, main_job_level = 40, sub_job_id = 9, sub_job_level = 20 },
}
local lines, printed, start_answers, used, sent, keys = {}, {}, { false, true }, false, {}, { closes = false }

local function record(name, answer)
    handlers[name] = function(...)
        calls[#calls + 1] = { name, ... }
        return answer and answer()
    end
end
record('start', function() return table.remove(start_answers, 1) end)
record('state')
record('mouse', function() return used end)
record('command')
record('packet')
record('stop')
handlers.line = function() return table.remove(lines, 1) end
local orders, injected = {}, {}
handlers.console = function() return table.remove(printed, 1) end
handlers.sends = function() return table.remove(orders, 1) end
handlers.opens = function() return keys.opens end
handlers.closes = function() return keys.closes end

local clock = 100
local console = {}
local environment = setmetatable({
    print = function(line) console[#console + 1] = line end,
    _addon = {},
    os = { clock = function() return clock end },
    package = { loadlib = function(path, name)
        assert(path == 'C:/w/addons/remapster2/remapster2.dll' and name == 'luaopen_remapster2')
        return function() return handlers end
    end },
    windower = {
        addon_path = 'C:/w/addons/remapster2/',
        add_to_chat = function(_, line) chat[#chat + 1] = line end,
        register_event = function(name, f) events[name] = f end,
        get_windower_settings = function() return { ui_x_res = 1280, ui_y_res = 720, x_res = 1920, y_res = 1080 } end,
        send_command = function(line) sent[#sent + 1] = line end,
        packets = { inject_outgoing = function(...) injected[#injected + 1] = { ... } end },
        ffxi = {
            get_player = function() return game.player end,
            get_info = function() return game.info end,
            get_mob_by_target = function(who) assert(who == 'me') return game.me end,
            get_map_data = function() return game.map end,
        },
    },
}, { __index = _G })

local function load_addon()
    events, chat, calls = {}, {}, {}
    setfenv(assert(loadfile('windower/remapster2.lua')), environment)()
end
local function same(got, want)
    local function text(t) local s = {} for i = 1, #t do s[i] = tostring(t[i]) end return table.concat(s, ' ') end
    if text(got) ~= text(want) then error(('got "%s", want "%s"'):format(text(got), text(want)), 2) end
end
local function frame()
    calls = {}
    events.prerender()
    return calls[#calls]
end

-- An old DLL that is still loaded: the addon says so and does nothing.
handlers.version = '0.0.9'
load_addon()
assert(#chat == 1 and chat[1]:find('Restart the game') and next(events) == nil)

handlers.version = environment._addon.version
load_addon()
assert(#chat == 0)

-- Starts again only after a second, and never once it worked.
frame()
same(calls[1], { 'start' })
frame()
same(calls[1], { 'state', true, 245, 1, 1, 2, -3, 0.5, false, 'Tester', 754, 6, 95, 5, 7, false })
game.info.menu_open = true
frame()
same(calls[1], { 'state', true, 245, 1, 1, 2, -3, 0.5, true, 'Tester', 754, 6, 95, 5, 7, false })
clock = clock + 1.1
frame()
same(calls[1], { 'start' })
clock = clock + 60
assert(#(frame() and calls) == 1)

-- What hides the map.
local hidden = { 'state', false }
game.me.status = 4
same({ frame()[2] }, { false })
for _, status in ipairs({ 2, 3 }) do
    game.me.status = status
    local call = frame()
    same({ call[2], call[16] }, { true, true })
end
game.me.status = 0
events['incoming chunk'](0x00B)
same(frame(), hidden)
events['incoming chunk'](0x00A)
same({ frame()[2] }, { true })
game.info.logged_in = false
same(frame(), hidden)
game.info.logged_in = true
local me = game.me
game.me = nil
same(frame(), hidden)
game.me, game.map = me, nil
same({ frame()[4] }, { -1 })

-- The mouse: pixels of the window, and only what the DLL used is kept from the game.
calls = {}
assert(events.mouse(1, 640, 180, 0, false) == nil)
same(calls[1], { 'mouse', 1, 960, 270, 0 })
used = true
assert(events.mouse(2, 0, 0, 0, true) == true, 'a release has to arrive also when somebody blocked it')
calls = {}
for _, kind in ipairs({ 1, 3, 4, 6, 10 }) do
    assert(events.mouse(kind, 0, 0, 0, true) == nil and #calls == 0)
end
assert(events.mouse(5, 0, 0, 0, true) == true, 'the right button too')

-- Keys: bound when the DLL asks for them, unbound when it does not any more, and nothing is sent in between.
assert(#sent == 0)
local function sends(opens, closes, ...)
    keys.opens, keys.closes, sent = opens, closes, {}
    frame()
    frame()
    same(sent, { ... })
end
sends('%!m', false, 'bind %!m rmap full')
sends('%!m', true, 'bind %escape rmap escape')
sends('%!m', false, 'unbind %escape')
-- A press belongs to one side: nothing is bound or unbound while its key is down. Other keys do not matter.
events.keyboard(17, true)
events.keyboard(1, true)
sends('%!m', true)
events.keyboard(1, false)
sends('%!m', true, 'bind %escape rmap escape')
events.keyboard(1, true)
sends('%!m', false)
events.keyboard(15, true)
events.keyboard(15, false)
sends('%!m', false)
events.keyboard(1, false)
sends('%!m', false, 'unbind %escape')
events.keyboard(50, true)
sends(nil, false)
events.keyboard(50, false)
sends(nil, false, 'unbind %!m')
sends('%^f5', true, 'bind %^f5 rmap full', 'bind %escape rmap escape')
events.keyboard(63, true)
sends('%!m', true)
events.keyboard(63, false)
sends('%!m', true, 'unbind %^f5', 'bind %!m rmap full')
events.keyboard(1, true)
sent = {}

-- Packets: ours go out as they are, those of a widescan and of a zone are handed over, and none is changed or kept.
frame()
assert(#injected == 0, 'nothing is sent by itself')
orders = { '\244\4\0\0\1\0\0\0', '\246\4\0\0\0\0\0\0' }
local first, second = orders[1], orders[2]
frame()
assert(#injected == 2)
same(injected[1], { 0x0F4, first })
same(injected[2], { 0x0F6, second })
frame()
assert(#injected == 2)
local function chunk(way, ...)
    calls = {}
    assert(events[way .. ' chunk'](...) == nil)
    return calls[1] or {}
end
same(chunk('incoming', 0x0F4, 'abc'), { 'packet', false, 0x0F4, 'abc' })
same(chunk('incoming', 0x0F5, 'abc', 'abc', false, true), { 'packet', false, 0x0F5, 'abc' })
same(chunk('incoming', 0x0F6, 'abc'), { 'packet', false, 0x0F6, 'abc' })
same(chunk('incoming', 0x00B, 'abc'), { 'packet', false, 0x00B, 'abc' })
same(chunk('incoming', 0x00A, 'abc'), { 'packet', false, 0x00A, 'abc' })
same(chunk('incoming', 0x00D, 'abc'), {})
same(chunk('outgoing', 0x0F4, 'abc', 'abc', true, false), { 'packet', true, 0x0F4, 'abc', 11, 40, 9, 20 })
same(chunk('outgoing', 0x0F5, 'abc', 'abc', false, false), { 'packet', true, 0x0F5, 'abc' })
same(chunk('outgoing', 0x0F6, 'abc', 'abc', false, false), { 'packet', true, 0x0F6, 'abc' })
same(chunk('outgoing', 0x0F4, 'abc', 'abc', false, true), {})
same(chunk('outgoing', 0x015, 'abc', 'abc', false, false), {})
game.player = nil
same(chunk('outgoing', 0x0F4, 'abc', 'abc', true, false), { 'packet', true, 0x0F4, 'abc' })

lines, printed = { 'one', 'two' }, { 'three', 'four' }
frame()
same(chat, { '[Remapster] one', '[Remapster] two' })
same(console, { 'Remapster: three', 'Remapster: four' })
events['addon command']('stats', 'x')
same(calls[#calls], { 'command', 'stats x' })
events.unload()
same(calls[#calls], { 'stop' })
same(sent, { 'unbind %!m', 'unbind %escape' })
print('windower.lua: ok')
