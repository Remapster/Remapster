-- Remapster 2 for Windower 4. The map is drawn by remapster2.dll, next to this file. This side only hands over what the
-- game's state is, the mouse and commands, binds the map's keys, and prints what the DLL has to say.
_addon.name = 'remapster2'
_addon.author = 'Akaden'
_addon.version = '0.1.0'
_addon.commands = { 'rmap' }

local CUTSCENE = 4 -- a character's status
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
-- The key that went down last, while it is down. Of a key that is held, the game would see the rest of the press as soon as it is
-- not bound any more: Escape would close the map and then clear the target. So unbinding waits for its release.
local held
local function bind(command, key)
    if key == bound[command] or bound[command] and held then
        return
    end
    if bound[command] then
        windower.send_command('unbind ' .. bound[command])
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
            info.menu_open)
    else
        native.state(false)
    end
    bind('full', native.opens())
    bind('close', native.closes() and '%escape' or nil)

    local line = native.line()
    while line do
        say(line)
        line = native.line()
    end
end)

-- The server ends a zone with packet 0x00B and begins the next with 0x00A.
windower.register_event('incoming chunk', function(id)
    if id == 0x00B then
        zoning = true
    elseif id == 0x00A then
        zoning = false
    end
end)

-- True keeps an event from the game.
windower.register_event('mouse', function(kind, x, y, delta, blocked)
    -- Somebody else keeps this press or turn, so it is not for us either. A release has to reach whoever got the press. 3 is the
    -- second press of a double click.
    if blocked and (kind == 1 or kind == 3 or kind == 10) then
        return
    end
    -- Windower counts in units of its interface, which can be scaled. The DLL knows the size of the game's picture.
    local size = windower.get_windower_settings()
    if native.mouse(kind, x / size.ui_x_res, y / size.ui_y_res, delta) then
        return true
    end
end)

local MODIFIERS = { [29] = true, [42] = true, [54] = true, [56] = true, [157] = true, [184] = true }
windower.register_event('keyboard', function(code, down)
    if down and not MODIFIERS[code] then
        held = code
    elseif code == held then
        held = nil
    end
end)

windower.register_event('addon command', function(...)
    native.command(table.concat({ ... }, ' '))
end)

windower.register_event('unload', function()
    held = nil
    bind('full', nil)
    bind('close', nil)
    native.stop()
end)
