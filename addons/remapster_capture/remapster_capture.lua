-- remapster_capture: records NPC/object positions in game for Remapster's gatherers.
-- Writes remapster-capture/1 JSON per zone to data/captures/<zone>.json. Local files only.

_addon.name = 'remapster_capture'
_addon.author = 'Remapster'
_addon.version = '1.0.0'
_addon.commands = {'remapster_capture', 'rcap'}

local config = require('config')
local texts = require('texts')
local core = require('capture_core')

local defaults = {
    include_mobs = false,
    filter = 'all',            -- all | travel | a Lua pattern matched against the name
    counter = true,
    flush_interval = 60,       -- seconds between automatic saves of changed zones
    sweep_per_frame = 32,      -- mob indices read per frame; a full sweep of 2304 takes 72 frames
    client_version = '',       -- empty: read the newest patch version from FINAL FANTASY XI/patch.cfg
    display = {pos = {x = 10, y = 300}, bg = {alpha = 160}, text = {size = 10, font = 'Consolas'}},
}
local settings = config.load(defaults)

local CAPTURED_BY = _addon.name .. ' ' .. _addon.version
local DATA_DIR = windower.addon_path .. 'data/'
local CAPTURE_DIR = DATA_DIR .. 'captures/'
local MAX_INDEX = 0x900    -- static NPCs, players and dynamic entities share 0x000-0x8FF

local stores = {}          -- zone -> store (core.new_store)
local pending = {}         -- index -> {model, look} from 0x00E, captured on the next frame
local skipped_types = {}   -- spawn_type -> count, for `status`
local session = {new = 0, changed = 0}
local current_zone
local sweep_index = 0
local next_flush = os.time() + settings.flush_interval
local next_counter = 0
local client_version
local wanted, windex
local accept

local function say(msg)
    windower.add_to_chat(207, 'rcap: ' .. msg)
end

---------------------------------------------------------------------------------------------- setup

local function read_client_version()
    if settings.client_version ~= '' then
        return settings.client_version
    end
    local root = windower.ffxi_path
    if type(root) == 'string' then
        if not root:match('[/\\]$') then
            root = root .. '/'
        end
        local fh = io.open(root .. 'patch.cfg', 'rb')
        if fh then
            local head = fh:read(8192)
            fh:close()
            local v = core.client_version_from_patch_cfg(head)
            if v then return v end
        end
    end
    return 'unknown'
end

local function load_wanted()
    local chunk, err = loadfile(windower.addon_path .. 'wanted.lua')
    local ok, t = pcall(chunk or error, err)
    if not (ok and type(t) == 'table' and type(t.zones) == 'table') then
        say('no wanted list (' .. tostring(ok and 'not a table' or t) .. '); coverage is off')
        t = {zones = {}}
    end
    wanted = t
    windex = core.index_wanted(wanted)
end

local function set_filter(mode)
    local f, err = core.make_filter(mode, windex)
    if not f then
        return false, err
    end
    accept = f
    settings.filter = mode
    return true
end

local function ensure_dirs()
    for _, d in ipairs({DATA_DIR, CAPTURE_DIR}) do
        if not windower.dir_exists(d) then
            windower.create_dir(d)
        end
    end
end

---------------------------------------------------------------------------------------------- files

local function zone_path(zone)
    return CAPTURE_DIR .. zone .. '.json'
end

local function store_for(zone)
    local s = stores[zone]
    if s then
        return s
    end
    s = core.new_store(zone)
    local fh = io.open(zone_path(zone), 'rb')
    if fh then
        local doc, err = core.decode(fh:read('*a'))
        fh:close()
        if doc then
            core.load(s, doc)
        else
            say('could not read ' .. zone .. '.json (' .. tostring(err) .. '); it will be rewritten')
        end
    end
    stores[zone] = s
    return s
end

-- Write one zone if it changed: to a temporary file first, so a crash never leaves half a file.
local function write_store(s)
    if not s.dirty then
        return false
    end
    ensure_dirs()
    local path = zone_path(s.zone)
    local fh, err = io.open(path .. '.tmp', 'wb')
    if not fh then
        say('cannot write ' .. path .. ': ' .. tostring(err))
        return false
    end
    fh:write(core.encode(s, client_version, CAPTURED_BY))
    fh:close()
    os.remove(path)
    os.rename(path .. '.tmp', path)
    s.dirty = false
    return true
end

local function flush_all()
    local zones = {}
    for zone, s in pairs(stores) do
        if write_store(s) then
            zones[#zones + 1] = zone
        end
    end
    next_flush = os.time() + settings.flush_interval
    return zones
end

------------------------------------------------------------------------------------------- capture

-- Read one mob slot and record it if it is an NPC/object (or a monster, when enabled) of this zone.
local function capture_index(index, now, extra)
    local mob = windower.ffxi.get_mob_by_index(index)
    if not mob or not mob.id then
        return
    end
    local t = mob.spawn_type
    if not core.accepts_type(t, settings.include_mobs) then
        if t ~= 1 and t ~= 13 then  -- players and the player's own character are expected
            skipped_types[t or 'nil'] = (skipped_types[t or 'nil'] or 0) + 1
        end
        return
    end
    local zone = core.zone_of(mob.id)
    if zone == nil or zone ~= current_zone or not core.valid_position(mob.x, mob.y, mob.z) then
        return
    end
    local o = {id = mob.id, index = mob.index or index, name = mob.name or '', x = mob.x, y = mob.y, z = mob.z,
               spawn_type = t, status = mob.status}
    if not accept(o) then
        return
    end
    local map_id = windower.ffxi.get_map_data(index)
    o.map_id = type(map_id) == 'number' and map_id or nil
    local s = store_for(zone)
    if extra then
        o.model, o.look = extra.model, extra.look
    elseif not (s.entities[o.id] and s.entities[o.id].model) and type(mob.models) == 'table' then
        o.model = mob.models[1]  -- until a 0x00E packet supplies the model
    end
    local r = core.observe(s, o, now)
    if r == 'new' then
        session.new = session.new + 1
    elseif r == 'changed' then
        session.changed = session.changed + 1
    end
end

-------------------------------------------------------------------------------------------- display

local counter = texts.new('', settings.display)

local function zone_line()
    local s = current_zone and stores[current_zone]
    local cov = core.coverage(current_zone and wanted.zones[current_zone], s)
    return s, cov
end

local function update_counter()
    if not settings.counter or not current_zone then
        counter:hide()
        return
    end
    local s, cov = zone_line()
    local text = string.format('rcap  zone %d: %d (+%d)', current_zone, s and s.count or 0, s and s.new or 0)
    if cov.total > 0 then
        text = text .. string.format('  wanted %d/%d', cov.captured, cov.total)
    end
    counter:text(text)
    counter:show()
end

---------------------------------------------------------------------------------------------- events

local function enter_zone(zone)
    flush_all()
    for z in pairs(stores) do
        if z ~= zone then stores[z] = nil end
    end
    pending = {}
    sweep_index = 0
    current_zone = zone
    if zone then store_for(zone) end
    update_counter()
end

windower.register_event('load', function()
    client_version = read_client_version()
    load_wanted()
    if not set_filter(settings.filter) then
        set_filter('all')
    end
    local info = windower.ffxi.get_info()
    if info and info.logged_in then
        enter_zone(info.zone)
    end
end)

windower.register_event('login', function()
    enter_zone(windower.ffxi.get_info().zone)
end)

windower.register_event('logout', function()
    enter_zone(nil)
end)

windower.register_event('zone change', function(new_zone)
    enter_zone(new_zone)
end)

windower.register_event('unload', function()
    flush_all()
    counter:destroy()
end)

-- 0x00E (NPC update): note the index and its look bytes; the mob array is read on the next frame,
-- after the client has applied the update. Nothing else happens per packet.
windower.register_event('incoming chunk', function(id, data)
    if id ~= 0x00E or not current_zone or #data < 0x34 then
        return
    end
    local lo, hi = data:byte(0x09, 0x0A)
    local l1, l2, l3, l4 = data:byte(0x31, 0x34)  -- 0x30: look header, 0x32: model (fields.lua)
    pending[lo + hi * 256] = {model = l3 + l4 * 256, look = string.format('%02x%02x%02x%02x', l1, l2, l3, l4)}
end)

windower.register_event('prerender', function()
    if not current_zone then
        return
    end
    local t = os.time()
    local now = core.iso(t)
    for index, extra in pairs(pending) do
        capture_index(index, now, extra)
        pending[index] = nil
    end
    for _ = 1, settings.sweep_per_frame do
        capture_index(sweep_index, now)
        sweep_index = (sweep_index + 1) % MAX_INDEX
    end
    if t >= next_flush then
        flush_all()
    end
    if t >= next_counter then
        next_counter = t + 1
        update_counter()
    end
end)

-------------------------------------------------------------------------------------------- commands

local commands = {}

function commands.status()
    local s, cov = zone_line()
    if not current_zone then
        say('not in a zone')
        return
    end
    say(string.format('zone %d: %d entities (%d new this visit)%s', current_zone, s.count, s.new,
        s.dirty and ', unsaved changes' or ''))
    if cov.total > 0 then
        say(string.format('wanted here: %d of %d captured (//rcap missing lists the rest)', cov.captured, cov.total))
    end
    say(string.format('session: %d new, %d updated; filter %s; monsters %s; client %s', session.new,
        session.changed, settings.filter, settings.include_mobs and 'on' or 'off', client_version))
    local skipped = {}
    for k, n in pairs(skipped_types) do
        skipped[#skipped + 1] = tostring(k) .. ' x' .. n
    end
    if #skipped > 0 then
        table.sort(skipped)
        say('skipped spawn types (observations): ' .. table.concat(skipped, ', '))
    end
end

function commands.flush()
    local zones = flush_all()
    say(#zones > 0 and ('saved zone ' .. table.concat(zones, ', ') .. ' to ' .. CAPTURE_DIR) or 'nothing to save')
end

function commands.filter(mode)
    if not mode then
        say('filter is ' .. settings.filter .. ' (all | travel | <Lua pattern>)')
        return
    end
    local ok, err = set_filter(mode)
    if not ok then
        say('bad pattern: ' .. tostring(err))
        return
    end
    settings:save()
    say('filter set to ' .. mode)
end

function commands.mobs()
    settings.include_mobs = not settings.include_mobs
    settings:save()
    say('monsters ' .. (settings.include_mobs and 'on' or 'off'))
end

function commands.counter()
    settings.counter = not settings.counter
    settings:save()
    update_counter()
    say('counter ' .. (settings.counter and 'on' or 'off'))
end

function commands.missing()
    if not current_zone then
        say('not in a zone')
        return
    end
    local _, cov = zone_line()
    if cov.total == 0 then
        say('nothing wanted in zone ' .. current_zone)
        return
    end
    say(string.format('zone %d: %d of %d wanted entities uncaptured', current_zone, #cov.missing, cov.total))
    for _, w in ipairs(cov.missing) do
        say(string.format('  %s  "%s"  index %d  (%s)', w.keys, w.name, w.index, string.format('0x%03X', w.index)))
    end
end

function commands.help()
    say('//rcap status | flush | filter [all|travel|<pattern>] | mobs | counter | missing')
end

windower.register_event('addon command', function(cmd, ...)
    local f = commands[(cmd or 'help'):lower()] or commands.help
    f(...)
end)
