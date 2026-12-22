-- Plain Lua 5.1 / LuaJIT tests for remapster_capture, with windower stubbed.
--   lua5.1 tests/test_capture.lua            (from addons/remapster_capture)
-- RCAP_KEEP=<dir> keeps the files written by the end-to-end test in <dir> (for the gatherer cross-check).

local here = (arg and arg[0] or ''):match('^(.*[/\\])tests[/\\]') or './'
package.path = here .. '?.lua;' .. package.path
local core = require('capture_core')

local tests, failures = {}, 0
local function test(name, fn) tests[#tests + 1] = {name, fn} end
local function eq(a, b, what)
    if a ~= b then error(string.format('%s: expected %s, got %s', what or 'value', tostring(b), tostring(a)), 2) end
end

local function sh_quote(s) return "'" .. s:gsub("'", "'\\''") .. "'" end
local function read(path)
    local fh = assert(io.open(path, 'rb')); local s = fh:read('*a'); fh:close(); return s
end
local function write(path, s)
    local fh = assert(io.open(path, 'wb')); fh:write(s); fh:close()
end
local function shell(cmd)
    local r = os.execute(cmd)
    return r == 0 or r == true
end
local function tempdir(keep)
    local d = keep and os.getenv('RCAP_KEEP') or (os.tmpname() .. '.d')
    os.execute('rm -rf ' .. sh_quote(d) .. ' && mkdir -p ' .. sh_quote(d))
    return d .. '/'
end

-- Port Jeuno (246) entities. Ids and indices are the DAT's; home point positions are the hand-placed
-- markers of addons/remapster/metadata/zones/246.json run back through client map record 246/0.
local ZONE = 246
local function npc_id(zone, index) return 0x1000000 + zone * 0x1000 + index end
local function jeuno_mobs()
    return {
        [57] = {id = npc_id(ZONE, 57), index = 57, name = 'Home Point #1', x = 37.188, y = 8.75, z = 0.0,
                spawn_type = 2, status = 0, models = {51}},
        [58] = {id = npc_id(ZONE, 58), index = 58, name = 'Home Point #2', x = -155.0, y = -4.062, z = 0.0,
                spawn_type = 2, status = 0, models = {51}},
        [90] = {id = npc_id(ZONE, 90), index = 90, name = '', x = 10, y = 20, z = -1, spawn_type = 34, status = 0},
        [91] = {id = npc_id(ZONE, 91), index = 91, name = 'Walker', x = 0.5, y = 1, z = 0, spawn_type = 2, status = 0},
        [200] = {id = npc_id(ZONE, 200), index = 200, name = 'Wild Rabbit', x = 5, y = 5, z = 0, spawn_type = 16},
        [1024] = {id = 0x0012D687, index = 1024, name = 'Someplayer', x = 1, y = 1, z = 0, spawn_type = 1},
        [92] = {id = npc_id(ZONE, 92), index = 92, name = 'Unplaced', x = 0, y = 0, z = 0, spawn_type = 2},
    }
end

------------------------------------------------------------------------------------------ windower stub

local real_time = os.time

local function new_game(addon_path)
    local g = {chat = {}, events = {}, zone = ZONE, mobs = jeuno_mobs(), map_id = 0, now = real_time()}
    os.time = function(t) return t and real_time(t) or g.now end
    local text_obj = {shown = false, value = ''}
    function text_obj:text(s) self.value = s end
    function text_obj:show() self.shown = true end
    function text_obj:hide() self.shown = false end
    function text_obj:destroy() end
    g.text = text_obj

    local settings_saved = 0
    package.loaded['config'] = {load = function(defaults)
        local s = {}
        for k, v in pairs(defaults) do s[k] = v end
        function s:save() settings_saved = settings_saved + 1 end
        return s
    end}
    package.loaded['texts'] = {new = function() return text_obj end}
    package.loaded['capture_core'] = nil

    _G._addon = {}
    _G.windower = {
        addon_path = addon_path,
        ffxi_path = addon_path .. 'ffxi',  -- no trailing slash on purpose
        add_to_chat = function(_, msg) g.chat[#g.chat + 1] = msg end,
        register_event = function(name, fn) g.events[name] = fn end,
        dir_exists = function(p) return shell('test -d ' .. sh_quote(p)) end,
        create_dir = function(p) return shell('mkdir -p ' .. sh_quote(p)) end,
        ffxi = {
            get_info = function() return {logged_in = true, zone = g.zone} end,
            get_mob_by_index = function(i) return g.mobs[i] end,
            get_map_data = function() return g.map_id, 0, 0 end,
        },
    }
    function g.fire(name, ...) return g.events[name](...) end
    function g.frames(n) for _ = 1, n do g.fire('prerender') end end
    function g.command(...) g.chat = {}; g.fire('addon command', ...); return table.concat(g.chat, '\n') end
    function g.sweep() g.frames(80) end  -- 0x900 indices / 32 per frame = 72 frames
    dofile(addon_path .. 'remapster_capture.lua')
    return g
end

-- An addon folder in a temp dir: the real sources plus a small wanted list and a fake patch.cfg.
local function install(keep)
    local d = tempdir(keep)
    for _, f in ipairs({'remapster_capture.lua', 'capture_core.lua'}) do write(d .. f, read(here .. f)) end
    write(d .. 'wanted.lua', [[return {client_tables = "test", zones = {
        [246] = {{key = "homepoint_1", id = 17784889, index = 57, name = "Home Point #1"},
                 {key = "homepoint_2", id = 17784890, index = 58, name = "Home Point #2"},
                 {key = "homepoint_3", id = 17784891, index = 59, name = "Home Point #3"}},
        [230] = {{key = "homepoint_1", id = 17719431, index = 135, name = "Home Point #1"}}}}]])
    os.execute('mkdir -p ' .. sh_quote(d .. 'ffxi'))
    write(d .. 'ffxi/patch.cfg', 'file patch.txt {\n30020917_0 1 2 3 x\n30261102_1 1 2 3 x\n30261102_0 1 2 3 x\n}\n')
    return d
end

local function capture_file(d, zone)
    local doc = assert(core.decode(read(d .. 'data/captures/' .. zone .. '.json')))
    local by_index = {}
    for _, e in ipairs(doc.entities) do by_index[e.index] = e end
    return doc, by_index
end

---------------------------------------------------------------------------------------------- core

test('zone_of reads the zone from an NPC id', function()
    eq(core.zone_of(17784889), 246, 'zone')
    eq(core.zone_of(npc_id(291, 0x7ff)), 291, 'zone > 255')
    eq(core.zone_of(0x0012D687), nil, 'player id')
end)

test('valid_position rejects the zero placeholder and NaN', function()
    eq(core.valid_position(0, 0, 0), false, 'zero')
    eq(core.valid_position(0 / 0, 1, 1), false, 'nan')
    eq(core.valid_position(1 / 0, 1, 1), false, 'inf')
    eq(core.valid_position(0, 0, -1), true, 'height only')
end)

test('a second observation at the same spot marks the entity stationary', function()
    local s = core.new_store(1)
    eq(core.observe(s, {id = 1, index = 1, x = 1, y = 2, z = 3}, 't1'), 'new', 'first')
    eq(s.entities[1].stationary, false, 'after one')
    eq(core.observe(s, {id = 1, index = 1, x = 1.05, y = 2, z = 3}, 't2'), 'changed', 'second')
    eq(s.entities[1].stationary, true, 'after two')
    eq(s.entities[1].captured_at, 't2', 'latest still sample')
    eq(core.observe(s, {id = 1, index = 1, x = 1.05, y = 2, z = 3}, 't3'), 'seen', 'third')
    eq(s.entities[1].captured_at, 't3', 'confirmation moves captured_at')
end)

test('a walker keeps its last still position, not where it walks', function()
    local s = core.new_store(1)
    core.observe(s, {id = 1, x = 1, y = 1, z = 0}, 't1')
    core.observe(s, {id = 1, x = 1, y = 1, z = 0}, 't2')
    core.observe(s, {id = 1, x = 5, y = 1, z = 0}, 't3')
    core.observe(s, {id = 1, x = 9, y = 1, z = 0}, 't4')
    local e = s.entities[1]
    eq(e.x, 1, 'x'); eq(e.captured_at, 't2', 'captured_at'); eq(e.last_seen, 't4', 'last_seen')
end)

test('a never-still entity keeps its latest position', function()
    local s = core.new_store(1)
    core.observe(s, {id = 1, x = 1, y = 1, z = 0}, 't1')
    core.observe(s, {id = 1, x = 4, y = 1, z = 0}, 't2')
    eq(s.entities[1].x, 4, 'x'); eq(s.entities[1].stationary, false, 'stationary')
end)

test('an empty name never replaces a known one', function()
    local s = core.new_store(1)
    core.observe(s, {id = 1, name = 'Home Point #1', x = 1, y = 1, z = 0}, 't1')
    core.observe(s, {id = 1, name = '', x = 1, y = 1, z = 0}, 't2')
    eq(s.entities[1].name, 'Home Point #1', 'name')
end)

test('encode then decode round-trips, with escapes and Latin-1 names', function()
    local s = core.new_store(5)
    core.observe(s, {id = npc_id(5, 2), index = 2, name = 'Qu"ote\\ \233', x = -85.3, y = 1 / 3, z = 0,
                     spawn_type = 2}, '2026-01-01T00:00:00Z')
    core.observe(s, {id = npc_id(5, 1), index = 1, name = '', x = 1, y = 2, z = 3, spawn_type = 34}, 'x')
    local text = core.encode(s, 'v', 'by')
    assert(not text:find('[\128-\255]'), 'non-ASCII byte in output')
    local doc = assert(core.decode(text))
    eq(doc.format, core.FORMAT, 'format'); eq(doc.zone, 5, 'zone'); eq(#doc.entities, 2, 'count')
    eq(doc.entities[1].index, 1, 'sorted by index')
    eq(doc.entities[2].name, 'Qu"ote\\ \233', 'name'); eq(doc.entities[2].y, 0.333, 'rounded')
    eq(doc.entities[1].map_id, nil, 'null map_id')
    assert(text:find('"map_id": null'), 'map_id written as null')
end)

test('an empty store encodes as a valid document', function()
    local doc = assert(core.decode(core.encode(core.new_store(7), 'v', 'by')))
    eq(#doc.entities, 0, 'entities')
end)

test('decode reports errors instead of raising', function()
    local v, err = core.decode('{"a": [1, 2,')
    eq(v, nil, 'value'); assert(err:find('json:'), err)
end)

test('load keeps only entries of the zone with positions', function()
    local s = core.new_store(5)
    local n = core.load(s, {format = core.FORMAT, entities = {
        {zone = 5, id = 1, index = 1, x = 1, y = 1, z = 1, captured_at = 'a'},
        {zone = 6, id = 2, index = 2, x = 1, y = 1, z = 1, captured_at = 'a'},
        {zone = 5, id = 3, index = 3, x = 0, y = 0, z = 0, captured_at = 'a'}}})
    eq(n, 1, 'loaded'); eq(s.dirty, false, 'not dirty')
    eq(core.observe(s, {id = 1, x = 1, y = 1, z = 1}, 'b'), 'changed', 'reconfirmed')
    eq(s.entities[1].stationary, true, 'stationary after reload')
end)

test('filters: all, travel, pattern, bad pattern', function()
    local wi = core.index_wanted({zones = {[1] = {{key = 'k', id = 9, index = 9, name = 'Home Point #1'}}}})
    eq(core.make_filter('all', wi)({name = 'x'}), true, 'all')
    local travel = core.make_filter('travel', wi)
    eq(travel({id = 9, name = ''}), true, 'by id'); eq(travel({id = 1, name = 'Home Point #1'}), true, 'by name')
    eq(travel({id = 1, name = 'Moogle'}), false, 'other')
    eq(core.make_filter('^survival', wi)({name = 'Survival Guide'}), true, 'pattern, case-insensitive')
    local f, err = core.make_filter('[', wi)
    eq(f, nil, 'bad pattern'); assert(err)
end)

test('coverage merges keys by id and lists the missing', function()
    local s = core.new_store(1)
    core.observe(s, {id = 1, x = 1, y = 1, z = 1}, 't')
    local cov = core.coverage({{key = 'a', id = 1, index = 1, name = 'A'}, {key = 'b', id = 2, index = 2, name = 'B'},
                               {key = 'c', id = 2, index = 2, name = 'B'}}, s)
    eq(cov.total, 2, 'total'); eq(cov.captured, 1, 'captured'); eq(cov.missing[1].keys, 'b,c', 'keys')
end)

test('client version is the newest patch in patch.cfg', function()
    eq(core.client_version_from_patch_cfg('30020917_0 x\n30261102_1 y\n30261102_0 z'), '30261102_1', 'version')
    eq(core.client_version_from_patch_cfg(''), nil, 'none')
end)

------------------------------------------------------------------------------------------- the addon

test('addon: captures NPCs and objects, skips players, monsters and placeholders', function()
    local d = install()
    local g = new_game(d)
    g.fire('load'); g.sweep()
    g.now = g.now + 1; g.frames(1)  -- the counter refreshes once a second
    local status = g.command('status')
    assert(status:find('zone 246: 4 entities'), status)
    assert(status:find('wanted here: 2 of 3'), status)
    assert(status:find('16 x'), 'monster type listed as skipped: ' .. status)
    eq(g.text.shown, true, 'counter shown')
    assert(g.text.value:find('wanted 2/3'), g.text.value)
end)

test('addon: missing lists the uncaptured wanted entity', function()
    local g = new_game(install())
    g.fire('load'); g.sweep()
    local out = g.command('missing')
    assert(out:find('1 of 3') and out:find('homepoint_3') and out:find('index 59'), out)
end)

test('addon: monsters only when toggled on', function()
    local g = new_game(install())
    g.fire('load'); g.command('mobs'); g.sweep()
    assert(g.command('status'):find('5 entities'), 'rabbit recorded')
end)

test('addon: filter travel keeps only wanted entities, bad pattern is refused', function()
    local g = new_game(install())
    g.fire('load'); g.command('filter', 'travel'); g.sweep()
    assert(g.command('status'):find('2 entities'), 'only home points')
    assert(g.command('filter', '[x'):find('bad pattern'), 'bad pattern refused')
end)

-- A 0x00E packet as the client receives it: 4-byte header, id 0x04, index 0x08, mask 0x0A, look 0x30.
local function npc_update(id, index, look4, name)
    local function le32(v) return string.char(v % 256, math.floor(v / 0x100) % 256, math.floor(v / 0x10000) % 256,
                                              math.floor(v / 0x1000000) % 256) end
    return string.char(0x0E, 0x1C, 0, 0) .. le32(id) .. string.char(index % 256, math.floor(index / 256), 0x0F)
        .. string.rep('\0', 0x30 - 0x0B) .. look4 .. (name or '') .. '\0\0\0'
end

test('parse_npc_update reads id, index, mask, model and look', function()
    local u = core.parse_npc_update(npc_update(npc_id(ZONE, 0x123), 0x123, string.char(1, 0, 0x33, 0x02)))
    eq(u.id, npc_id(ZONE, 0x123), 'id'); eq(u.index, 0x123, 'index'); eq(u.mask, 0x0F, 'mask')
    eq(u.model, 0x233, 'model'); eq(u.look, '01003302', 'look')
    eq(core.parse_npc_update(string.rep('\0', 0x33)), nil, 'short packet')
end)

test('addon: 0x00E packets supply model and look', function()
    local d = install()
    local g = new_game(d)
    g.fire('load')
    g.fire('incoming chunk', 0x0E, npc_update(npc_id(ZONE, 57), 57, string.char(0, 0, 51, 0), 'Home Point #1'))
    g.frames(1)
    g.command('flush')
    local _, by_index = capture_file(d, ZONE)
    eq(by_index[57].model, 51, 'model'); eq(by_index[57].look, '00003300', 'look')
end)

-- The in-game failure: on the frame after a spawn packet the slot is not filled in yet (spawn type 0,
-- no position), so a look read only on that frame was lost and the sweep later recorded the entity
-- without one.
test('addon: the look survives until the slot of a new entity is filled in', function()
    local d = install()
    local g = new_game(d)
    local hp = g.mobs[57]
    g.mobs[57] = {id = hp.id, index = 57, name = '', x = 0, y = 0, z = 0, spawn_type = 0}
    g.fire('load')
    g.fire('incoming chunk', 0x0E, npc_update(hp.id, 57, string.char(0, 0, 51, 0), 'Home Point #1'))
    g.frames(1)
    assert(g.command('skipped', '0'):find('index 57'), 'unfilled slot listed as skipped')
    g.mobs[57] = hp
    g.sweep()
    assert(g.command('skipped', '0'):find('0 skipped'), 'no longer skipped once filled in')
    assert(g.command('status'):find('recorded after first reading as spawn type: 0 x1'), 'settled type 0 counted')
    assert(g.command('status'):find('looks: 1 of 4 entities; 1 0x00E'), 'status counts looks and packets')
    g.command('flush')
    local _, by_index = capture_file(d, ZONE)
    eq(by_index[57].look, '00003300', 'look'); eq(by_index[57].model, 51, 'model')
end)

test('addon: a packet that arrives before the zone change event is kept', function()
    local d = install()
    local g = new_game(d)
    g.fire('load')
    g.zone = 230
    g.mobs = {[135] = {id = npc_id(230, 135), index = 135, name = 'Home Point #1', x = 1, y = 2, z = 3, spawn_type = 2}}
    g.fire('incoming chunk', 0x0E, npc_update(npc_id(230, 135), 135, string.char(0, 0, 51, 0)))
    g.fire('zone change', 230, ZONE)
    g.sweep()
    g.command('flush')
    local _, by_index = capture_file(d, 230)
    eq(by_index[135].look, '00003300', 'look')
end)

test('addon: zone change writes the old zone; unload and reload keep the data', function()
    local d = install(true)
    local g = new_game(d)
    g.fire('load'); g.sweep(); g.sweep()
    g.mobs[91].x = 30; g.sweep()  -- the walker moves after standing still
    g.zone = 230; g.mobs = {}
    g.fire('zone change', 230, ZONE)
    local doc, by_index = capture_file(d, ZONE)
    eq(doc.format, 'remapster-capture/1', 'format')
    eq(doc.client_version, '30261102_1', 'client version from patch.cfg')
    eq(#doc.entities, 4, 'entities')
    local hp = by_index[57]
    for _, k in ipairs({'zone', 'id', 'index', 'name', 'x', 'y', 'z', 'map_id', 'model', 'spawn_type', 'captured_at'}) do
        assert(hp[k] ~= nil, 'missing ' .. k)
    end
    eq(hp.id, 17784889, 'id'); eq(hp.map_id, 0, 'map_id'); eq(hp.stationary, true, 'stationary')
    eq(by_index[91].x, 0.5, 'walker keeps its still spot')
    eq(by_index[90].name, '', 'empty-named object kept')
    assert(hp.captured_at:match('^%d%d%d%d%-%d%d%-%d%dT%d%d:%d%d:%d%dZ$'), hp.captured_at)
    g.fire('unload')

    local g2 = new_game(d)
    g2.zone = ZONE
    g2.fire('load')
    assert(g2.command('status'):find('zone 246: 4 entities %(0 new'), 'reloaded from file')
end)

test('addon: entities of another zone are ignored while zoning', function()
    local g = new_game(install())
    g.fire('load')
    g.zone = 230
    g.fire('zone change', 230, ZONE)
    g.sweep()  -- the mob array still holds Port Jeuno entities
    assert(g.command('status'):find('zone 230: 0 entities'), 'stale entities skipped')
end)

test('addon: changed zones are saved on the flush timer', function()
    local d = install()
    local g = new_game(d)
    g.fire('load'); g.sweep()
    local f = io.open(d .. 'data/captures/246.json')
    eq(f, nil, 'nothing written yet')
    g.now = g.now + 61; g.frames(1)
    eq(#capture_file(d, ZONE).entities, 4, 'written after 60 s')
end)

test('addon: flush with nothing new says so', function()
    local g = new_game(install())
    g.fire('load')
    assert(g.command('flush'):find('nothing to save'))
end)

------------------------------------------------------------------------------------------------- run

for _, t in ipairs(tests) do
    local ok, err = pcall(t[2])
    print((ok and 'ok   ' or 'FAIL ') .. t[1] .. (ok and '' or ('\n     ' .. tostring(err))))
    if not ok then failures = failures + 1 end
end
print(string.format('%d tests, %d failed', #tests, failures))
os.exit(failures == 0 and 0 or 1)
