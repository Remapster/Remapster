-- Pure capture logic for remapster_capture: no windower calls, so plain Lua 5.1 can test it.
--
-- A store holds one zone's entities, keyed by entity id. Each entity keeps one chosen sample:
-- the latest position seen twice in a row (stationary), or else the latest position seen.

local core = {}

core.FORMAT = 'remapster-capture/1'
core.STILL = 0.1          -- yalms per axis: two observations this close mean the entity stood still
core.NPC_TYPES = {[2] = true, [34] = true}
core.MOB_TYPE = 16

-- Zone of an NPC/object id (0x01000000 | zone << 12 | index); nil for ids outside that range.
function core.zone_of(id)
    if type(id) ~= 'number' or math.floor(id / 0x1000000) ~= 1 then
        return nil
    end
    return math.floor(id / 0x1000) % 0x1000
end

function core.accepts_type(spawn_type, include_mobs)
    return core.NPC_TYPES[spawn_type] == true or (include_mobs and spawn_type == core.MOB_TYPE)
end

-- The fields of an incoming 0x00E (NPC update) packet that the capture uses, or nil for a packet too
-- short to hold them. `data` is the whole packet with its 4-byte header, so the offsets are those of
-- Windower's packets/fields.lua: id 0x04, index 0x08, mask 0x0A, look 0x30-0x33, model short 0x32.
function core.parse_npc_update(data)
    if type(data) ~= 'string' or #data < 0x34 then
        return nil
    end
    local i1, i2, i3, i4 = data:byte(0x05, 0x08)
    local x1, x2 = data:byte(0x09, 0x0A)
    local l1, l2, l3, l4 = data:byte(0x31, 0x34)
    return {id = i1 + i2 * 0x100 + i3 * 0x10000 + i4 * 0x1000000, index = x1 + x2 * 0x100, mask = data:byte(0x0B),
            model = l3 + l4 * 0x100, look = string.format('%02x%02x%02x%02x', l1, l2, l3, l4)}
end

function core.iso(t)
    return os.date('!%Y-%m-%dT%H:%M:%SZ', t)
end

local function finite(v)
    return type(v) == 'number' and v == v and v ~= math.huge and v ~= -math.huge
end

-- A usable position: finite numbers, not the all-zero placeholder of an entity the client has not placed.
function core.valid_position(x, y, z)
    return finite(x) and finite(y) and finite(z) and not (x == 0 and y == 0 and z == 0)
end

local function close(a, x, y, z)
    return math.abs(a.x - x) <= core.STILL and math.abs(a.y - y) <= core.STILL and math.abs(a.z - z) <= core.STILL
end

----------------------------------------------------------------------------------------------- store

function core.new_store(zone)
    return {zone = zone, entities = {}, count = 0, new = 0, dirty = false}
end

-- Record one observation o = {id, index, name, x, y, z, map_id, model, look, spawn_type, status}
-- taken at ISO time `now`. Returns 'new', 'changed' or 'seen'.
function core.observe(store, o, now)
    local e = store.entities[o.id]
    if not e then
        e = {zone = store.zone, id = o.id, index = o.index, name = o.name or '', x = o.x, y = o.y, z = o.z,
             map_id = o.map_id, model = o.model, look = o.look, spawn_type = o.spawn_type, status = o.status,
             captured_at = now, first_seen = now, last_seen = now, stationary = false, samples = 1,
             last = {x = o.x, y = o.y, z = o.z}}
        store.entities[o.id] = e
        store.count = store.count + 1
        store.new = store.new + 1
        store.dirty = true
        return 'new'
    end

    local changed = false
    e.samples = e.samples + 1
    e.last_seen = now
    if close(e.last, o.x, o.y, o.z) then
        if not e.stationary or not close(e, o.x, o.y, o.z) then
            changed = true
        end
        e.stationary = true
        e.x, e.y, e.z, e.captured_at = o.x, o.y, o.z, now
        e.map_id = o.map_id or e.map_id
    elseif not e.stationary then
        e.x, e.y, e.z, e.captured_at = o.x, o.y, o.z, now
        e.map_id = o.map_id or e.map_id
        changed = true
    end
    e.last.x, e.last.y, e.last.z = o.x, o.y, o.z

    -- Descriptive fields follow the newest observation; an empty name never replaces a known one.
    if o.name and o.name ~= '' and o.name ~= e.name then e.name, changed = o.name, true end
    if o.model ~= nil and o.model ~= e.model then e.model, changed = o.model, true end
    if o.look ~= nil and o.look ~= e.look then e.look, changed = o.look, true end
    if o.status ~= nil and o.status ~= e.status then e.status, changed = o.status, true end
    if o.spawn_type ~= nil and o.spawn_type ~= e.spawn_type then e.spawn_type, changed = o.spawn_type, true end
    if o.index ~= nil and o.index ~= e.index then e.index, changed = o.index, true end

    if changed then
        store.dirty = true
        return 'changed'
    end
    return 'seen'
end

-- Entities read back from a capture document of the same zone. Their sample becomes the reference
-- position, so a later observation at the same spot confirms it as stationary.
function core.load(store, doc)
    if type(doc) ~= 'table' or doc.format ~= core.FORMAT or type(doc.entities) ~= 'table' then
        return 0
    end
    local n = 0
    for _, d in ipairs(doc.entities) do
        if d.zone == store.zone and type(d.id) == 'number' and core.valid_position(d.x, d.y, d.z)
                and not store.entities[d.id] then
            store.entities[d.id] = {
                zone = d.zone, id = d.id, index = d.index, name = d.name or '', x = d.x, y = d.y, z = d.z,
                map_id = d.map_id, model = d.model, look = d.look, spawn_type = d.spawn_type, status = d.status,
                captured_at = d.captured_at, first_seen = d.first_seen or d.captured_at,
                last_seen = d.last_seen or d.captured_at, stationary = d.stationary == true,
                samples = tonumber(d.samples) or 1, last = {x = d.x, y = d.y, z = d.z}}
            store.count = store.count + 1
            n = n + 1
        end
    end
    return n
end

------------------------------------------------------------------------------------------------ json

local escapes = {['"'] = '\\"', ['\\'] = '\\\\', ['\b'] = '\\b', ['\f'] = '\\f', ['\n'] = '\\n',
                 ['\r'] = '\\r', ['\t'] = '\\t'}

-- Client names are single-byte text; bytes above 0x7f are written as their Latin-1 code points so
-- the file is always valid UTF-8 JSON.
local function json_string(s)
    return '"' .. s:gsub('[%c"\\\128-\255]', function(c)
        return escapes[c] or string.format('\\u%04x', c:byte())
    end) .. '"'
end

local function json_value(v)
    local t = type(v)
    if v == nil then
        return 'null'
    elseif t == 'boolean' then
        return tostring(v)
    elseif t == 'number' then
        if v == math.floor(v) and math.abs(v) < 2^53 then
            return string.format('%d', v)
        end
        return (string.format('%.3f', v):gsub('0+$', ''):gsub('%.$', ''))
    end
    return json_string(tostring(v))
end

-- remapster-capture/1 fields first, in the documented order, then this addon's optional extras.
core.ENTITY_FIELDS = {'zone', 'id', 'index', 'name', 'x', 'y', 'z', 'map_id', 'model', 'spawn_type', 'captured_at',
                      'first_seen', 'last_seen', 'stationary', 'samples', 'status', 'look'}

-- The capture document of a store: one entity per line, sorted by index then id, so re-runs diff per entity.
function core.encode(store, client_version, captured_by)
    local list = {}
    for _, e in pairs(store.entities) do
        list[#list + 1] = e
    end
    table.sort(list, function(a, b)
        if (a.index or -1) ~= (b.index or -1) then
            return (a.index or -1) < (b.index or -1)
        end
        return a.id < b.id
    end)
    local out = {
        '{\n',
        ' "format": ', json_string(core.FORMAT), ',\n',
        ' "client_version": ', json_value(client_version), ',\n',
        ' "captured_by": ', json_value(captured_by), ',\n',
        ' "zone": ', json_value(store.zone), ',\n',
        ' "entities": [',
    }
    for i, e in ipairs(list) do
        local parts = {}
        for j, k in ipairs(core.ENTITY_FIELDS) do
            parts[j] = '"' .. k .. '": ' .. json_value(e[k])
        end
        out[#out + 1] = (i == 1 and '\n  {' or ',\n  {') .. table.concat(parts, ', ') .. '}'
    end
    out[#out + 1] = (#list > 0 and '\n ]\n}\n' or ']\n}\n')
    return table.concat(out)
end

-- A small JSON reader, enough for the files this addon writes (and any other plain JSON).
function core.decode(s)
    local pos = 1
    local value

    local function fail(msg)
        error(string.format('json: %s at byte %d', msg, pos), 0)
    end
    local function ws()
        pos = s:find('[^ \t\r\n]', pos) or #s + 1
    end
    local function str()
        local buf = {}
        pos = pos + 1
        while true do
            local c = s:sub(pos, pos)
            if c == '' then fail('unterminated string') end
            if c == '"' then pos = pos + 1; return table.concat(buf) end
            if c == '\\' then
                local n = s:sub(pos + 1, pos + 1)
                if n == 'u' then
                    local code = tonumber(s:sub(pos + 2, pos + 5), 16) or fail('bad \\u escape')
                    buf[#buf + 1] = code < 256 and string.char(code) or '?'
                    pos = pos + 6
                else
                    local map = {b = '\b', f = '\f', n = '\n', r = '\r', t = '\t'}
                    buf[#buf + 1] = map[n] or n
                    pos = pos + 2
                end
            else
                local stop = s:find('["\\]', pos) or #s + 1
                buf[#buf + 1] = s:sub(pos, stop - 1)
                pos = stop
            end
        end
    end
    function value()
        ws()
        local c = s:sub(pos, pos)
        if c == '{' then
            local t = {}
            pos = pos + 1; ws()
            if s:sub(pos, pos) == '}' then pos = pos + 1; return t end
            while true do
                ws()
                if s:sub(pos, pos) ~= '"' then fail('expected key') end
                local k = str(); ws()
                if s:sub(pos, pos) ~= ':' then fail('expected :') end
                pos = pos + 1
                t[k] = value(); ws()
                local d = s:sub(pos, pos); pos = pos + 1
                if d == '}' then return t end
                if d ~= ',' then fail('expected , or }') end
            end
        elseif c == '[' then
            local t = {}
            pos = pos + 1; ws()
            if s:sub(pos, pos) == ']' then pos = pos + 1; return t end
            while true do
                t[#t + 1] = value(); ws()
                local d = s:sub(pos, pos); pos = pos + 1
                if d == ']' then return t end
                if d ~= ',' then fail('expected , or ]') end
            end
        elseif c == '"' then
            return str()
        end
        -- JSON null reads as nil: absent and null fields mean the same thing here.
        if s:sub(pos, pos + 3) == 'true' then pos = pos + 4; return true end
        if s:sub(pos, pos + 4) == 'false' then pos = pos + 5; return false end
        if s:sub(pos, pos + 3) == 'null' then pos = pos + 4; return nil end
        local num = s:match('^-?%d+%.?%d*[eE]?[-+]?%d*', pos)
        if not num or num == '' then fail('unexpected character') end
        pos = pos + #num
        return tonumber(num) or fail('bad number')
    end

    local ok, result = pcall(function()
        local v = value(); ws()
        if pos <= #s then fail('trailing data') end
        return v
    end)
    if not ok then return nil, result end
    return result
end

-------------------------------------------------------------------------------------- wanted entities

-- Index of the wanted list (wanted.lua) for the filter: ids and names over every zone.
function core.index_wanted(wanted)
    local ids, names = {}, {}
    for _, rows in pairs((wanted and wanted.zones) or {}) do
        for _, r in ipairs(rows) do
            ids[r.id] = true
            names[r.name] = true
        end
    end
    return {ids = ids, names = names}
end

-- Filter predicate for observations. mode: 'all', 'travel' (in the wanted list), or a Lua pattern
-- matched case-insensitively against the name. Returns nil and an error for a bad pattern.
function core.make_filter(mode, windex)
    if mode == nil or mode == '' or mode == 'all' then
        return function() return true end
    elseif mode == 'travel' then
        return function(o) return windex.ids[o.id] or windex.names[o.name] or false end
    end
    local pattern = mode:lower()
    local ok, err = pcall(string.find, '', pattern)
    if not ok then
        return nil, err
    end
    return function(o) return (o.name or ''):lower():find(pattern) ~= nil end
end

-- Coverage of one zone: wanted entities (merged by id, keys joined) split into captured and missing.
function core.coverage(rows, store)
    local by_id, order = {}, {}
    for _, r in ipairs(rows or {}) do
        local w = by_id[r.id]
        if w then
            w.keys = w.keys .. ',' .. r.key
        else
            w = {id = r.id, index = r.index, name = r.name, keys = r.key}
            by_id[r.id] = w
            order[#order + 1] = w
        end
    end
    local missing, captured = {}, 0
    for _, w in ipairs(order) do
        if store and store.entities[w.id] then
            captured = captured + 1
        else
            missing[#missing + 1] = w
        end
    end
    return {total = #order, captured = captured, missing = missing}
end

-- The newest client patch version (e.g. 30261102_1) from the head of FINAL FANTASY XI/patch.cfg.
-- Its first block lists every patch of patch.txt, which every client update touches.
function core.client_version_from_patch_cfg(head)
    local best
    for v in (head or ''):gmatch('%d%d%d%d%d%d%d%d_%d+') do
        if not best or v > best then best = v end
    end
    return best
end

return core
