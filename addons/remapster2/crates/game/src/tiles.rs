//! The tile thread: files, unpacking and drawing maps, at the lowest priority, so that the game never notices.
use crate::{
    addon,
    addon::Shared,
    chat::Line,
    guard,
    parts::{Folders, Worker},
    report, win,
};
use rm_core::{
    swap::{Receiver, Sender},
    work::{Done, Wanted},
};
use std::{
    sync::{Arc, Mutex},
    time::Duration,
};

/// One piece of work may need this much memory in one block. A game that is this short of it gets no new tiles.
const ROOM: usize = 32 << 20;
/// While there is nothing to do. Nobody wakes this thread, so that nobody can get stuck waking it.
const REST: Duration = Duration::from_millis(15);

pub struct Ends {
    pub shared: Arc<Shared>,
    pub done: Sender<Done>,
    pub spare: Receiver<Vec<u8>>,
}

/// Starts the thread for one session. It ends by itself after the session; nobody waits for it.
pub fn start(session: u32, folders: Folders, ends: Ends) -> Result<(), String> {
    std::thread::Builder::new()
        .name("remapster2 tiles".into())
        .stack_size(4 << 20) // SVG groups are drawn one inside the other
        .spawn(move || {
            #[cfg(feature = "standin")]
            let _count = crate::standin::CountThread::new();
            win::lowest_priority();
            if let Err(why) = guard::caught(guard::Entry::Tiles, || work(session, folders, ends))
                && addon::end(session)
            {
                report::off(Line::Tiles, why);
            }
        })
        .map(drop)
        .map_err(|e| format!("The map could not start its thread: {e}"))
}

/// Held by the thread that uses the players' settings. A new session waits here until the last one has written them.
static FILES: Mutex<()> = Mutex::new(());

fn work(session: u32, folders: Folders, mut ends: Ends) {
    let _files = FILES.lock().unwrap_or_else(|e| e.into_inner());
    #[cfg(not(feature = "standin"))]
    rm_raster::skin::read_with(|n| win::game_file(&format!("ROM/0/{}.DAT", 13 + n), rm_raster::skin::LIMIT));
    let mut worker = Worker::new(folders); // here, as it reads files
    let (mut wanted, mut seen, mut short) = (Wanted::default(), 0, false);
    'session: while addon::is_live(session) {
        #[cfg(feature = "standin")]
        crate::standin::panic_if_asked(guard::Entry::Tiles);
        let room = win::has_free_block(ROOM);
        if !room && !short {
            Line::Tiles.say("The game is short of memory: the map draws no new tiles until some is free.");
        }
        short = !room;
        ends.shared.wanted.take(&mut seen, &mut wanted);
        let done = if room {
            worker.step(&wanted, &mut || ends.spare.receive().unwrap_or_default())
        } else {
            worker.step_short(&wanted)
        };
        let Some(mut done) = done else {
            while ends.spare.receive().is_some() {} // a rest is long: the game can use this memory better
            std::thread::sleep(REST);
            continue;
        };
        if let Done::More = done {
            continue;
        }
        if let Done::Say(line) = done {
            Line::Tiles.say(line);
            continue;
        }
        if let Done::Console(line) = done {
            Line::Console.say(line);
            continue;
        }
        if let Done::Log(line) = done {
            report::log(line);
            continue;
        }
        if let Done::Index(index) = &done {
            report::maps(index.version);
        }
        while let Err(back) = ends.done.send(done) {
            if !addon::is_live(session) {
                break 'session;
            }
            done = back;
            std::thread::sleep(REST);
        }
    }
    ends.shared.wanted.take(&mut seen, &mut wanted);
    worker.finish(&wanted);
}
