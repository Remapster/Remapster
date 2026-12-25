//! The game's packets for its widescan and for tracking, as far as we read and send them. `Order` is all that this addon can ever
//! send to the server, and only `scan` makes one.
use crate::state::{Kind, Name, World};

/// The numbers of the packets. Each means one thing on the way out and another on the way in.
const SCAN: u16 = 0x0F4;
const TRACK: u16 = 0x0F5;
const STATE: u16 = 0x0F6;
/// A zone begins, and one ends.
const ZONES: [u16; 2] = [0x00A, 0x00B];
/// The game has room for this many characters in a zone; 0 is nobody.
const PLACES: u16 = 0x900;

/// What goes to the server.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Order {
    /// Who is around?
    Scan,
    /// Where is this one, until further notice?
    Track(u16),
    /// No more of that.
    Stop,
}

impl Order {
    pub fn id(self) -> u16 {
        match self {
            Self::Scan => SCAN,
            Self::Track(_) => TRACK,
            Self::Stop => STATE,
        }
    }

    /// The whole packet. The launcher fills in the number that counts them.
    pub fn bytes(self) -> [u8; 8] {
        let value = match self {
            Self::Scan => 1,
            Self::Track(index) => u32::from(index),
            Self::Stop => 0,
        };
        let ([id, high], v) = (self.id().to_le_bytes(), value.to_le_bytes());
        // The size is in the seven bits above the id, in pairs of bytes.
        [id, high | 4, 0, 0, v[0], v[1], v[2], v[3]]
    }
}

/// What we understand of a packet.
#[derive(Clone, Copy, Debug, PartialEq)]
pub enum Packet {
    /// The game or somebody's addon sent one of these, or we did.
    Sent(Order),
    /// The list of a scan begins, or ends. With an error it only ends.
    List(bool),
    Found(Found),
    /// Where the one that is tracked is now.
    At {
        index: u16,
        level: u8,
        at: World,
    },
    /// This one is not tracked any more: it was lost, or that was the end.
    Lost(u16),
    /// The player goes to another zone.
    Zone,
}

/// One result of a scan.
#[derive(Clone, Copy, Debug, Default, PartialEq)]
pub struct Found {
    pub index: u16,
    pub level: u8,
    pub kind: Kind,
    /// Yalms from where the player was, to the east and to the north. Nobody says how high up.
    pub away: [f32; 2],
    /// Almost always empty, also when there is one that may be cut.
    pub name: Name,
}

/// `sent`: it goes to the server. `data`: all of it with its header. `None` for what does not concern us, or makes no sense.
pub fn read(sent: bool, id: u16, data: &[u8]) -> Option<Packet> {
    let word = |at: usize| Some(u16::from_le_bytes(data.get(at..at + 2)?.try_into().ok()?));
    let long = |at: usize| Some(u32::from_le_bytes(data.get(at..at + 4)?.try_into().ok()?));
    if ZONES.contains(&id) {
        return (!sent).then_some(Packet::Zone);
    }
    if ![SCAN, TRACK, STATE].contains(&id) || word(0)? & 0x1FF != id {
        return None;
    }
    let somebody = |index: &u16| (1..PLACES).contains(index);
    if sent {
        let value = long(4)?;
        return Some(Packet::Sent(match id {
            SCAN => Order::Scan,
            TRACK => Order::Track(u16::try_from(value).ok().filter(somebody)?),
            _ => Order::Stop,
        }));
    }
    match id {
        SCAN => {
            let name = data.get(12..28)?;
            let name = Name::new(std::str::from_utf8(name.split(|b| *b == 0).next()?).unwrap_or_default());
            let kind = match data[7] & 7 {
                2 => Kind::Monster,
                1 => Kind::Npc,
                0 if !name.is_empty() => Kind::Npc,
                _ => return None,
            };
            let away = [word(8)?, word(10)?].map(|v| f32::from(v as i16));
            // One that fills its place may go on, and would not fit the live one.
            let name = if name.0[14] == 0 { name } else { Name::default() };
            Some(Packet::Found(Found { index: word(4).filter(somebody)?, level: data[6], kind, away, name }))
        }
        TRACK => {
            let state = long(20)?;
            let index = word(18).filter(somebody)?;
            if matches!(state, 2 | 3) {
                return Some(Packet::Lost(index));
            }
            let [east, down, north] = [long(4)?, long(8)?, long(12)?].map(f32::from_bits);
            let known = [east, down, north].iter().all(|v| v.abs() < 1e5);
            known.then_some(Packet::At { index, level: data[16], at: World { east, north, height: -down } })
        }
        _ => match long(4)? {
            1 => Some(Packet::List(true)),
            2 | 10.. => Some(Packet::List(false)),
            _ => None,
        },
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    /// As the test server sent it: a monster 21 yalms to the east and 40 to the north.
    const FOUND: [u8; 28] = {
        let mut p = [0; 28];
        (p[0], p[1], p[2], p[4], p[5], p[6], p[7], p[8], p[10]) = (0xF4, 0x0E, 0x0D, 0x4A, 1, 15, 2, 21, 40);
        p
    };

    fn position(index: u16, state: u32, at: [f32; 3]) -> Vec<u8> {
        let mut p = vec![0xF5, 0x0C, 0, 0];
        at.iter().for_each(|v| p.extend(v.to_le_bytes()));
        p.extend([15, 0]);
        p.extend(index.to_le_bytes());
        p.extend(state.to_le_bytes());
        p
    }

    #[test]
    fn what_we_send() {
        assert_eq!(Order::Scan.bytes(), [0xF4, 4, 0, 0, 1, 0, 0, 0]);
        assert_eq!(Order::Track(0x14A).bytes(), [0xF5, 4, 0, 0, 0x4A, 1, 0, 0]);
        assert_eq!(Order::Stop.bytes(), [0xF6, 4, 0, 0, 0, 0, 0, 0]);
        for order in [Order::Scan, Order::Track(7), Order::Stop] {
            assert_eq!(read(true, order.id(), &order.bytes()), Some(Packet::Sent(order)));
        }
    }

    #[test]
    fn what_we_hear() {
        let mut found =
            Found { index: 0x14A, level: 15, kind: Kind::Monster, away: [21.0, 40.0], name: Name::default() };
        assert_eq!(read(false, SCAN, &FOUND), Some(Packet::Found(found)));
        let mut p = FOUND;
        (p[7], p[8], p[9], p[10], p[11]) = (1 | 0xF8, 0x9C, 0xFF, 0xE8, 0xFF);
        (found.kind, found.away) = (Kind::Npc, [-100.0, -24.0]);
        assert_eq!(read(false, SCAN, &p), Some(Packet::Found(found)), "only three bits say what it is");
        p[7] = 0;
        assert_eq!(read(false, SCAN, &p), None, "nothing in particular");
        p[12..16].copy_from_slice(b"Moog");
        found.name = Name::new("Moog");
        assert_eq!(read(false, SCAN, &p), Some(Packet::Found(found)), "but this has a name");
        p[12..28].copy_from_slice(b"Goblin Ambusher ");
        found.name = Name::default();
        p[7] = 1;
        assert_eq!(read(false, SCAN, &p), Some(Packet::Found(found)), "this one may be cut");

        let at = World { east: 249.5, north: 31.75, height: 0.5 };
        for (state, want) in [
            (0, Packet::At { index: 9, level: 15, at }),
            (1, Packet::At { index: 9, level: 15, at }),
            (2, Packet::Lost(9)),
            (3, Packet::Lost(9)),
        ] {
            assert_eq!(read(false, TRACK, &position(9, state, [249.5, -0.5, 31.75])), Some(want));
        }
        for (state, want) in [(0, None), (1, Some(true)), (2, Some(false)), (10, Some(false))] {
            assert_eq!(read(false, STATE, &[0xF6, 4, 0, 0, state, 0, 0, 0]), want.map(Packet::List));
        }
        for id in ZONES {
            assert_eq!([false, true].map(|sent| read(sent, id, &[])), [Some(Packet::Zone), None]);
        }
    }

    #[test]
    fn what_is_too_short_too_long_or_wrong() {
        let position = position(9, 1, [1.0, 2.0, 3.0]);
        let state = [0xF6, 4, 0, 0, 1, 0, 0, 0];
        for (sent, id, whole) in [
            (false, SCAN, &FOUND[..]),
            (false, TRACK, &position),
            (false, STATE, &state),
            (true, SCAN, &Order::Scan.bytes()),
            (true, TRACK, &Order::Track(7).bytes()),
            (true, STATE, &Order::Stop.bytes()),
        ] {
            for length in 0..whole.len() {
                assert_eq!(read(sent, id, &whole[..length]), None, "{id:X} with {length} bytes");
            }
            let known = read(sent, id, whole);
            assert!(known.is_some());
            assert_eq!(read(sent, id, &[whole, &[0xFF; 300]].concat()), known, "what comes after it is not ours");
            assert_eq!(read(sent, id + 1, whole), None, "the header says something else");
            for byte in 0..=255 {
                read(sent, id, &vec![byte; whole.len()]);
            }
        }
        // Nobody, somebody whom the game has no place for, and places that are none.
        assert_eq!(read(true, TRACK, &Order::Track(0).bytes()), None);
        assert_eq!(read(true, TRACK, &[0xF5, 4, 0, 0, 7, 0, 1, 0]), None);
        for index in [0, 0x900, 0xFFFF] {
            assert_eq!(read(false, TRACK, &self::position(index, 1, [0.0; 3])), None);
            let mut p = FOUND;
            p[4..6].copy_from_slice(&index.to_le_bytes());
            assert_eq!(read(false, SCAN, &p), None);
        }
        for at in [[f32::NAN, 0.0, 0.0], [0.0, f32::INFINITY, 0.0], [0.0, 0.0, 1e9]] {
            assert_eq!(read(false, TRACK, &self::position(9, 1, at)), None);
        }
        assert_eq!(read(false, 0x0F7, &FOUND), None);
    }
}
