-- Remapster 2 for Windower 4. The map is drawn by remapster2.dll, next to this file. This side only hands over what the
-- game's state is, the mouse and commands, binds the map's keys, and prints what the DLL has to say.
_addon.name = 'remapster2'
_addon.author = 'Akaden'
_addon.version = '0.7.0' -- of the code. A package has the commit behind it, as the DLL
_addon.commands = { 'rmap' }

local CUTSCENE = 4 -- a character's status
local FALLEN = { [2] = true, [3] = true } -- the second one while somebody fights them
local RETRY = 1 -- seconds between two tries to start

local function say(line)
    windower.add_to_chat(207, '[Remapster] ' .. line)
end

local open, problem = package.loadlib(windower.addon_path .. 'remapster2.dll', 'luaopen_remapster2')
local native = open and open()
if not native then
    say('remapster2.dll does not load: ' .. tostring(problem or 'it does not fit this Windower.'))
    return
end
-- A loaded DLL stays until the game closes, so after an update the old one is still there.
if native.version ~= _addon.version then
    say('This is version ' .. _addon.version .. ', but the game still has ' .. tostring(native.version)
        .. ' loaded. Restart the game to use the map.')
    return
end

local settled, next_try = false, 0
local zoning = false

-- Windower keeps a key from the game only when it is bound. So each key is bound just while it does something here: `bound` has
-- the key of each command.
local bound = {}
-- The names of the keys that can be bound, by scan code, and which of them are down.
local names, down = { [1] = 'escape', [87] = 'f11', [88] = 'f12' }, {}
for first, row in pairs({ [2] = '1234567890', [16] = 'qwertyuiop', [30] = 'asdfghjkl', [44] = 'zxcvbnm' }) do
    for i = 1, #row do
        names[first + i - 1] = row:sub(i, i)
    end
end
for i = 1, 10 do
    names[58 + i] = 'f' .. i
end

local function is_down(key)
    return key and down[key:match('%w+$')]
end

-- A whole press belongs to one side, so a key that is down is neither bound nor unbound. Else Escape would close the map and then,
-- not bound any more, clear the target.
local function bind(command, key)
    local old = bound[command]
    if key == old or is_down(old) or is_down(key) then
        return
    end
    if old then
        windower.send_command('unbind ' .. old)
    end
    if key then
        windower.send_command('bind ' .. key .. ' rmap ' .. command)
    end
    bound[command] = key
end

windower.register_event('prerender', function()
    -- The game has no Direct3D device yet when addons load with it.
    if not settled and os.clock() >= next_try then
        settled = native.start()
        next_try = os.clock() + RETRY
    end

    local info = windower.ffxi.get_info()
    local me = info.logged_in and not zoning and windower.ffxi.get_mob_by_target('me')
    if me then
        native.state(me.status ~= CUTSCENE, info.zone, windower.ffxi.get_map_data() or -1, me.x, me.y, me.z, me.facing,
            info.menu_open, me.name, info.time, info.day, info.moon, info.moon_phase, info.weather,
            FALLEN[me.status] or false)
    else
        native.state(false)
    end
    bind('full', native.opens())
    bind('escape', native.closes() and '%escape' or nil)

    -- What a click has asked for. Nothing else is ever sent.
    local packet = native.sends()
    while packet do
        windower.packets.inject_outgoing(packet:byte(), packet)
        packet = native.sends()
    end

    local line = native.line()
    while line do
        say(line)
        line = native.line()
    end
    line = native.console()
    while line do
        print('Remapster: ' .. line)
        line = native.console()
    end
end)

-- The packets of a widescan and of tracking. Each has another meaning on its way in. They are only read.
local SCAN = 0x0F4
local widescan = { [SCAN] = true, [0x0F5] = true, [0x0F6] = true }

-- The server ends a zone with packet 0x00B and begins the next with 0x00A.
windower.register_event('incoming chunk', function(id, data)
    if id == 0x00B then
        zoning = true
    elseif id == 0x00A then
        zoning = false
    elseif not widescan[id] then
        return
    end
    native.packet(false, id, data)
end)

-- Those of the game, of other addons, and our own.
windower.register_event('outgoing chunk', function(id, data, _, _, blocked)
    if not widescan[id] or blocked then
        return
    end
    local me = id == SCAN and windower.ffxi.get_player() or {}
    native.packet(true, id, data, me.main_job_id, me.main_job_level, me.sub_job_id, me.sub_job_level)
end)

-- True keeps an event from the game.
windower.register_event('mouse', function(kind, x, y, delta, blocked)
    -- Somebody else keeps this press or turn, so it is not for us either. A release has to reach whoever got the press. 1 is the
    -- left button and 4 the right one, 3 and 6 are the second press of a double click, and 10 is the wheel.
    if blocked and (kind == 1 or kind == 3 or kind == 4 or kind == 6 or kind == 10) then
        return
    end
    -- Windower counts in units of its interface, which can be scaled. It goes by the size that the window had at the start, and the
    -- DLL knows the one that it has now.
    local size = windower.get_windower_settings()
    if native.mouse(kind, x * size.x_res / size.ui_x_res, y * size.y_res / size.ui_y_res, delta) then
        return true
    end
end)

windower.register_event('keyboard', function(code, pressed)
    if names[code] then
        down[names[code]] = pressed or nil
    end
end)

windower.register_event('addon command', function(...)
    native.command(table.concat({ ... }, ' '))
end)

windower.register_event('unload', function()
    down = {}
    bind('full', nil)
    bind('escape', nil)
    native.stop()
end)
