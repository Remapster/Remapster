//! Draws a core `DrawList` on the game's device. Nothing in a list can make it read out of range: every index is checked
//! first, and a part of a list with a mistake draws nothing at all.
use crate::{
    cursor::{Quad, stretched},
    d3d8::{Block, Device, Hr, MAX_TRIANGLES, Res, Staging, Texture, Vertex},
    hooks,
};
use rm_core::{
    draw::{Batch, DrawList, Rect, Tex, Upload},
    widget::PerWidget,
    work::{PAPER_PARTS, TILE},
};

/// More than the frames that a driver lets wait for the graphics card, which are three at the most.
const STAGINGS: usize = 4;

pub enum Fail {
    /// The list has a mistake: ours, not the device's.
    List(&'static str),
    Device(Hr),
    /// Resets of the device would go unseen, and fail because of us.
    Hooks(&'static str),
}

impl From<Hr> for Fail {
    fn from(hr: Hr) -> Self {
        Fail::Device(hr)
    }
}

/// What of a list is drawn.
#[derive(Clone, Copy, PartialEq)]
pub enum Part {
    All,
    /// What belongs over everything the game draws, see `DrawList::over`.
    Over,
    /// The rest of it.
    Under,
}

pub struct Renderer {
    pub screen: [u32; 2],
    tiles: Vec<Option<Texture>>,
    sheets: PerWidget<Option<Texture>>,
    labels: Option<Texture>,
    mask: Option<Texture>,
    frame: Option<Texture>,
    pins: Option<Texture>,
    moving: Option<Texture>,
    paper: [Option<Texture>; PAPER_PARTS as usize],
    /// Every tile goes through one of these, in turn. A new one each time costs several times as much, most of it for fresh
    /// memory, and managed textures would keep a second copy of every tile in the game's 2 GB. With a single one the next write
    /// waits until the graphics card has read the last tile: up to 3.4 ms when they come in frames that follow each other.
    staging: Vec<Staging>,
    turn: usize,
    /// The same for all other pictures, in the size of the last one. After a start that is the names, which come again for every
    /// map.
    other: Option<Staging>,
    ours: Block,
    /// The game's values of the same states while we draw.
    games: Block,
    /// The states of the game's cursor while that waits.
    cursors: Block,
    /// The game's cursor, for the screen, until all of ours is drawn.
    waiting: Option<Quad>,
    vertices: Vec<Vertex>,
}

/// Gives the game its states back: at the end of a draw, after an error, and while a panic unwinds.
struct Restore<'a>(Device<'a>, &'a Block);

impl Drop for Restore<'_> {
    fn drop(&mut self) {
        let _ = self.0.apply(self.1);
    }
}

/// Every state we depend on or change; the block that saves the game's values is recorded with this too.
fn states(d: Device, screen: [u32; 2]) -> Res {
    d.full_viewport(screen)?;
    d.plain_vertices()?;
    for (state, value) in [
        (7, 0),    // ZENABLE
        (8, 3),    // FILLMODE: solid
        (9, 2),    // SHADEMODE: gouraud
        (14, 0),   // ZWRITEENABLE
        (15, 0),   // ALPHATESTENABLE
        (19, 2),   // SRCBLEND: one, as our colours are premultiplied
        (20, 6),   // DESTBLEND: 1 - source alpha
        (22, 1),   // CULLMODE: none
        (27, 1),   // ALPHABLENDENABLE
        (28, 0),   // FOGENABLE
        (29, 0),   // SPECULARENABLE
        (40, 0),   // EDGEANTIALIAS
        (52, 0),   // STENCILENABLE
        (128, 0),  // WRAP0
        (129, 0),  // WRAP1
        (137, 0),  // LIGHTING
        (152, 0),  // CLIPPLANEENABLE
        (168, 15), // COLORWRITEENABLE: all
        (171, 1),  // BLENDOP: add
    ] {
        d.render_state(state, value)?;
    }
    for stage in [0, 1] {
        d.set_texture(stage, None)?;
        for (state, value) in [
            (COLOROP, MODULATE),
            (2, 2), // COLORARG1: the texture
            (3, 1), // COLORARG2: what the stage before gave, in stage 0 the vertex colour
            (ALPHAOP, MODULATE),
            (5, 2),      // ALPHAARG1
            (6, 1),      // ALPHAARG2
            (11, stage), // TEXCOORDINDEX: stage 1 takes the mask's coordinates
            (13, 3),     // ADDRESSU: clamp
            (14, 3),     // ADDRESSV: clamp
            (16, 2),     // MAGFILTER: linear
            (17, 2),     // MINFILTER: linear
            (18, 0),     // MIPFILTER: none
            (24, 0),     // TEXTURETRANSFORMFLAGS: none
            (28, 1),     // RESULTARG: to the next stage
        ] {
            d.stage_state(stage, state, value)?;
        }
    }
    d.stage_state(2, COLOROP, DISABLE)?;
    d.stage_state(2, ALPHAOP, DISABLE)
}
const COLOROP: u32 = 1;
const ALPHAOP: u32 = 4;
const DISABLE: u32 = 1;
const MODULATE: u32 = 4;

impl Renderer {
    pub fn new(d: Device) -> Result<Renderer, Fail> {
        let screen = d.back_buffer_size()?;
        let staging = d.staging(TILE, TILE)?;
        hooks::watch_behind(&staging).map_err(Fail::Hooks)?;
        let ours = d.record(|| states(d, screen))?;
        let blocks = d.record(|| states(d, screen)).and_then(|games| match d.record(|| states(d, screen)) {
            Ok(cursors) => Ok((games, cursors)),
            Err(e) => {
                d.delete(games);
                Err(e)
            }
        });
        let (games, cursors) = match blocks {
            Ok(blocks) => blocks,
            Err(e) => {
                d.delete(ours);
                return Err(e.into());
            }
        };
        Ok(Renderer {
            screen,
            tiles: Vec::new(),
            sheets: Default::default(),
            labels: None,
            mask: None,
            frame: None,
            pins: None,
            moving: None,
            paper: Default::default(),
            staging: vec![staging],
            turn: 0,
            other: None,
            ours,
            games,
            cursors,
            waiting: None,
            vertices: Vec::new(),
        })
    }

    /// Frees everything we have on the device. The game's reset fails while any of it is left.
    pub fn release(self, d: Device) {
        d.delete(self.ours);
        d.delete(self.games);
        d.delete(self.cursors);
    }

    fn place(&mut self, tex: Tex) -> &mut Option<Texture> {
        match tex {
            Tex::Tile(n) => {
                let n = usize::from(n);
                if self.tiles.len() <= n {
                    self.tiles.resize_with(n + 1, || None);
                }
                &mut self.tiles[n]
            }
            Tex::Sheet(widget) => &mut self.sheets[widget],
            Tex::Labels => &mut self.labels,
            Tex::Mask => &mut self.mask,
            Tex::Frame => &mut self.frame,
            Tex::Pins => &mut self.pins,
            Tex::Moving => &mut self.moving,
            Tex::Paper(n) => &mut self.paper[usize::from(n % PAPER_PARTS)],
        }
    }

    fn texture(&self, tex: Tex) -> Option<&Texture> {
        match tex {
            Tex::Tile(n) => self.tiles.get(usize::from(n))?.as_ref(),
            Tex::Sheet(widget) => self.sheets[widget].as_ref(),
            Tex::Labels => self.labels.as_ref(),
            Tex::Mask => self.mask.as_ref(),
            Tex::Frame => self.frame.as_ref(),
            Tex::Pins => self.pins.as_ref(),
            Tex::Moving => self.moving.as_ref(),
            Tex::Paper(n) => self.paper.get(usize::from(n))?.as_ref(),
        }
    }

    pub fn upload(&mut self, d: Device, upload: &Upload) -> Result<(), Fail> {
        let (w, h) = (upload.pixels.w, upload.pixels.h);
        let side = |n: u32| n.is_power_of_two() && n <= 4096;
        if !side(w) || !side(h) || upload.pixels.data.len() != w as usize * h as usize * 4 {
            return Err(Fail::List("a texture of a wrong size"));
        }
        if self.texture(upload.to).is_none_or(|t| (t.w, t.h) != (w, h)) {
            *self.place(upload.to) = None; // first, so that both never exist at once
            *self.place(upload.to) = Some(d.texture(w, h)?);
        }
        let tile = (w, h) == (TILE, TILE);
        if !tile && self.other.as_ref().is_none_or(|s| (s.w, s.h) != (w, h)) {
            self.other = None;
            self.other = Some(d.staging(w, h)?);
        }
        if tile {
            self.turn = (self.turn + 1) % STAGINGS;
            if self.turn >= self.staging.len() {
                // With too little memory for another one, those that are there have to do.
                self.staging.extend(d.staging(TILE, TILE).ok());
                self.turn = self.staging.len() - 1;
            }
        }
        let staging = self.other.as_ref().filter(|_| !tile).unwrap_or(&self.staging[self.turn]);
        staging.write(&upload.pixels.data)?;
        if let Some(texture) = self.texture(upload.to) {
            d.copy(staging, texture)?;
        }
        Ok(())
    }

    pub fn draw(&mut self, d: Device, list: &DrawList, part: Part) -> Result<(), Fail> {
        self.vertices.clear();
        let over = list.batches.get(list.over.clone()).ok_or(Fail::List("a part that is not there"))?;
        let (before, after) = (&list.batches[..list.over.start], &list.batches[list.over.end..]);
        let batches = match part {
            Part::All => [before, over, after],
            Part::Over => [over, &[], &[]],
            Part::Under => [before, &[], after],
        };
        let batches = || batches.into_iter().flatten();
        for batch in batches() {
            self.check(list, batch).map_err(Fail::List)?;
        }
        if self.vertices.is_empty() {
            return Ok(());
        }
        d.capture(&self.games)?;
        let _restore = Restore(d, &self.games);
        d.apply(&self.ours)?;
        let mut left = self.vertices.as_slice();
        for batch in batches() {
            #[cfg(feature = "standin")]
            crate::standin::panic_if_asked(crate::guard::Entry::Draw);
            let (vertices, rest) = left.split_at(batch.count as usize);
            left = rest;
            d.set_texture(0, self.texture(batch.tex))?;
            d.set_texture(1, batch.mask.and(self.mask.as_ref()))?;
            let op = if batch.mask.is_some() { MODULATE } else { DISABLE };
            d.stage_state(1, COLOROP, op)?;
            d.stage_state(1, ALPHAOP, op)?;
            d.triangles(vertices)?;
        }
        Ok(())
    }

    /// Keeps the game's cursor for `draw_cursor`. The game may be drawing to a picture of its interface that has another size than the
    /// screen. False when that cannot be: then the game draws the cursor as always.
    pub fn keep_cursor(&mut self, d: Device, quad: &Quad) -> bool {
        self.waiting = None;
        if let (Ok(size), Ok(())) = (d.target_size(), d.capture(&self.cursors)) {
            self.waiting = Some(stretched(quad, size, self.screen));
        }
        self.waiting.is_some()
    }

    /// Draws the cursor that waits, if there is one: the game's own picture with the game's own states, over all of ours.
    pub fn draw_cursor(&mut self, d: Device) -> Result<(), Fail> {
        let Some(quad) = self.waiting.take() else { return Ok(()) };
        d.capture(&self.games)?;
        let _restore = Restore(d, &self.games);
        d.apply(&self.cursors)?;
        d.full_viewport(self.screen)?;
        Ok(d.games_quad(&quad)?)
    }

    /// Checks a batch and adds its vertices to ours. Positions must be on the screen, which also keeps out what is not a
    /// number: drivers are not made for either.
    fn check(&mut self, list: &DrawList, batch: &Batch) -> Result<(), &'static str> {
        let (first, count) = (batch.first as usize, batch.count as usize);
        if count == 0 || !count.is_multiple_of(3) || count / 3 > MAX_TRIANGLES {
            return Err("a wrong number of vertices");
        }
        let vertices =
            first.checked_add(count).and_then(|end| list.vertices.get(first..end)).ok_or("missing vertices")?;
        if self.texture(batch.tex).is_none() || (batch.mask.is_some() && self.mask.is_none()) {
            return Err("a missing texture");
        }
        let [right, bottom] = self.screen.map(|n| n as f32 + 1.0);
        if !vertices.iter().all(|v| (-1.0..=right).contains(&v.x) && (-1.0..=bottom).contains(&v.y)) {
            return Err("a corner off the screen");
        }
        let mask = batch.mask.unwrap_or(Rect { x: 0.0, y: 0.0, w: 1.0, h: 1.0 });
        self.vertices.extend(vertices.iter().map(|v| Vertex {
            // Direct3D 8 puts the middle of a pixel at a whole number, the core at a half.
            x: v.x - 0.5,
            y: v.y - 0.5,
            z: 0.0,
            rhw: 1.0,
            color: v.color,
            uv: [v.u, v.v],
            mask: [(v.x - mask.x) / mask.w, (v.y - mask.y) / mask.h],
        }));
        Ok(())
    }
}
