//! The part of Direct3D 8 that we use, by place in the method tables of d3d8.h. No crate has it: Microsoft's starts at
//! Direct3D 9. What this module exports is safe once `Device::from_raw` got a live device.
use crate::{
    cursor::{Corner, Quad},
    view::{self, Matrix},
};
use rm_core::state::Eye;
use std::{ffi::c_void, marker::PhantomData, mem::transmute, ptr::null_mut};

pub type Raw = *mut c_void;

/// A failed call.
#[derive(Clone, Copy, Debug)]
pub struct Hr(pub i32);
pub type Res<T = ()> = Result<T, Hr>;
/// D3DERR_INVALIDCALL, for calls we refuse ourselves.
const INVALID: Hr = Hr(0x8876_086Cu32 as i32);

/// Places in the device's method table that we replace.
pub mod slot {
    pub const RESET: usize = 14;
    pub const PRESENT: usize = 15;
    pub const SET_RENDER_TARGET: usize = 31;
    pub const END_SCENE: usize = 35;
    pub const DRAW_PRIMITIVE: usize = 70;
    pub const DRAW_INDEXED: usize = 71;
    pub const DRAW_UP: usize = 72;
    pub const DRAW_INDEXED_UP: usize = 73;
}

const RELEASE: usize = 2;
mod device {
    pub const TEST_COOPERATIVE_LEVEL: usize = 3;
    pub const GET_CREATION_PARAMETERS: usize = 9;
    pub const GET_BACK_BUFFER: usize = 16;
    pub const CREATE_TEXTURE: usize = 20;
    pub const UPDATE_TEXTURE: usize = 29;
    pub const GET_RENDER_TARGET: usize = 32;
    pub const GET_TRANSFORM: usize = 38;
    pub const SET_VIEWPORT: usize = 40;
    pub const SET_RENDER_STATE: usize = 50;
    pub const BEGIN_STATE_BLOCK: usize = 52;
    pub const END_STATE_BLOCK: usize = 53;
    pub const APPLY_STATE_BLOCK: usize = 54;
    pub const CAPTURE_STATE_BLOCK: usize = 55;
    pub const DELETE_STATE_BLOCK: usize = 56;
    pub const SET_TEXTURE: usize = 61;
    pub const SET_TEXTURE_STAGE_STATE: usize = 63;
    pub const SET_VERTEX_SHADER: usize = 76;
    pub const SET_STREAM_SOURCE: usize = 83;
    pub const SET_PIXEL_SHADER: usize = 88;
}
mod surface {
    pub const GET_DESC: usize = 8;
}
mod texture {
    pub const GET_DEVICE: usize = 3;
    pub const LOCK_RECT: usize = 16;
    pub const UNLOCK_RECT: usize = 17;
}

const A8R8G8B8: u32 = 21;
const TRIANGLES: u32 = 4;
pub const STRIP: u32 = 5;
/// D3DTS_VIEW and D3DTS_PROJECTION.
const VIEW: u32 = 2;
const PROJECTION: u32 = 3;

#[repr(C)]
struct CreationParameters {
    adapter: u32,
    kind: u32,
    window: Raw,
    flags: u32,
}

#[repr(C)]
struct Viewport {
    x: u32,
    y: u32,
    w: u32,
    h: u32,
    min_z: f32,
    max_z: f32,
}

#[repr(C)]
struct LockedRect {
    pitch: i32,
    bits: *mut u8,
}

/// Format, type, usage, pool, size, multisample type, width, height.
type SurfaceDesc = [u32; 8];

/// Method `i` of a COM object.
///
/// # Safety
/// `this` is a live COM object whose method table has a place `i`.
unsafe fn method(this: Raw, i: usize) -> *const c_void {
    // SAFETY: a COM object starts with the pointer to its method table; the rest is the caller's promise.
    unsafe { *(*this.cast::<*const *const c_void>()).add(i) }
}

macro_rules! call {
    ($this:expr, $slot:expr $(, $a:expr => $t:ty)*) => {{
        let this: Raw = $this;
        // SAFETY: `Com` and `Device` only hold live objects, the place and its signature are those of d3d8.h, and every pointer
        // among the arguments points to something that outlives the call.
        let hr = unsafe {
            let f: unsafe extern "system" fn(Raw $(, $t)*) -> i32 = transmute(method(this, $slot));
            f(this $(, $a)*)
        };
        if hr < 0 { Err(Hr(hr)) } else { Ok(()) }
    }};
}

/// One counted reference to a COM object.
struct Com(Raw);

impl Com {
    fn new(p: Raw) -> Res<Com> {
        if p.is_null() { Err(INVALID) } else { Ok(Com(p)) }
    }

    /// Width and height, of a surface.
    fn size(&self) -> Res<[u32; 2]> {
        let mut desc: SurfaceDesc = [0; 8];
        call!(self.0, surface::GET_DESC, &mut desc => *mut SurfaceDesc)?;
        Ok([desc[6], desc[7]])
    }
}

impl Drop for Com {
    fn drop(&mut self) {
        // SAFETY: the object is alive because we own a reference, which we give back here and never use again.
        unsafe {
            let release: unsafe extern "system" fn(Raw) -> u32 = transmute(method(self.0, RELEASE));
            release(self.0);
        }
    }
}

// SAFETY: the renderer that holds these sits in a static, which asks for Send. Only the thread that draws ever makes, uses or
// drops one: it is the only one that gets a `Device`.
unsafe impl Send for Com {}

/// A texture in video memory, lost at a reset.
pub struct Texture {
    com: Com,
    pub w: u32,
    pub h: u32,
}

/// A texture in ordinary memory, from which `Device::copy` fills one in video memory.
pub struct Staging {
    com: Com,
    pub w: u32,
    pub h: u32,
}

impl Staging {
    /// The device that made the texture. Behind a launcher's own device, that is Direct3D's.
    pub fn device(&self) -> Res<Raw> {
        let mut p = null_mut();
        call!(self.com.0, texture::GET_DEVICE, &mut p => *mut Raw)?;
        // The reference it came with goes back at once: the texture keeps its device alive.
        Com::new(p).map(|device| device.0)
    }

    /// Writes the whole picture: `h` rows of `w` pixels without gaps.
    pub fn write(&self, pixels: &[u8]) -> Res {
        let row = self.w as usize * 4;
        if pixels.len() != row * self.h as usize {
            return Err(INVALID);
        }
        let mut to = LockedRect { pitch: 0, bits: null_mut() };
        call!(self.com.0, texture::LOCK_RECT, 0 => u32, &mut to => *mut LockedRect, null_mut() => Raw, 0 => u32)?;
        let pitch = to.pitch as usize;
        let fits = !to.bits.is_null() && to.pitch > 0 && pitch >= row;
        if fits {
            for (y, from) in pixels.chunks_exact(row).enumerate() {
                // SAFETY: the lock covers `h` rows of `pitch` bytes. There are `h` chunks of `row` bytes, and `row` is at most
                // `pitch`. The memory is Direct3D's own, so it does not overlap ours.
                unsafe { std::ptr::copy_nonoverlapping(from.as_ptr(), to.bits.add(y * pitch), row) };
            }
        }
        call!(self.com.0, texture::UNLOCK_RECT, 0 => u32)?;
        if fits { Ok(()) } else { Err(INVALID) }
    }
}

/// A recorded set of device states. Freed with `Device::delete`: it has no reference of its own that could be dropped.
pub struct Block(u32);

#[repr(C)]
#[derive(Clone, Copy)]
pub struct Vertex {
    pub x: f32,
    pub y: f32,
    pub z: f32,
    pub rhw: f32,
    pub color: u32,
    pub uv: [f32; 2],
    pub mask: [f32; 2],
}
/// XYZRHW, DIFFUSE and two sets of texture coordinates: the fields of `Vertex` in order.
const VERTEX_FORMAT: u32 = 0x004 | 0x040 | 0x200;
/// What every device can draw in one call.
pub const MAX_TRIANGLES: usize = 65_535;

/// The game's device, borrowed for one call of the game.
#[derive(Clone, Copy)]
pub struct Device<'a>(Raw, PhantomData<&'a ()>);

impl Device<'_> {
    /// # Safety
    /// `p` is an IDirect3DDevice8 that lives as long as the result, and this is the thread that draws with it.
    pub unsafe fn from_raw(p: Raw) -> Self {
        Device(p, PhantomData)
    }

    /// False while the device is lost, as after Alt+Tab from full screen, and until the game has reset it.
    pub fn ready(self) -> bool {
        call!(self.0, device::TEST_COOPERATIVE_LEVEL).is_ok()
    }

    fn back_buffer(self) -> Res<Com> {
        let mut p = null_mut();
        call!(self.0, device::GET_BACK_BUFFER, 0 => u32, 0 => u32, &mut p => *mut Raw)?;
        Com::new(p)
    }

    pub fn back_buffer_size(self) -> Res<[u32; 2]> {
        self.back_buffer()?.size()
    }

    /// The window that the game made the device for, null if it named none.
    pub fn window(self) -> Res<Raw> {
        let mut about = CreationParameters { adapter: 0, kind: 0, window: null_mut(), flags: 0 };
        call!(self.0, device::GET_CREATION_PARAMETERS, &mut about => *mut CreationParameters)?;
        Ok(about.window)
    }

    /// Whether the game draws to the back buffer now, and not to a texture.
    pub fn on_back_buffer(self) -> bool {
        matches!((self.back_buffer(), self.target()), (Ok(back), Ok(target)) if back.0 == target.0)
    }

    fn target(self) -> Res<Com> {
        let mut p = null_mut();
        call!(self.0, device::GET_RENDER_TARGET, &mut p => *mut Raw)?;
        Com::new(p)
    }

    /// The size of the picture that the game draws to now.
    pub fn target_size(self) -> Res<[u32; 2]> {
        self.target()?.size()
    }

    /// The game's camera: where it looks, and what it sees if that can be told. These are the matrices that the game gave Direct3D to
    /// draw the world with, and they stay there until the next frame. `None` when that is no camera in the game's world.
    pub fn camera(self) -> Option<(f32, Option<Eye>)> {
        let matrix = |which: u32| {
            let mut matrix = [[0.0; 4]; 4];
            call!(self.0, device::GET_TRANSFORM, which => u32, &mut matrix => *mut Matrix).ok()?;
            Some(matrix)
        };
        let view = matrix(VIEW)?;
        let to = view::direction(&view)?;
        Some((to, matrix(PROJECTION).and_then(|projection| view::eye(&view, &projection))))
    }

    fn create_texture(self, w: u32, h: u32, pool: u32) -> Res<Com> {
        let mut p = null_mut();
        call!(self.0, device::CREATE_TEXTURE, w => u32, h => u32, 1 => u32, 0 => u32, A8R8G8B8 => u32, pool => u32,
            &mut p => *mut Raw)?;
        Com::new(p)
    }

    pub fn texture(self, w: u32, h: u32) -> Res<Texture> {
        Ok(Texture { com: self.create_texture(w, h, 0)?, w, h })
    }

    pub fn staging(self, w: u32, h: u32) -> Res<Staging> {
        Ok(Staging { com: self.create_texture(w, h, 2)?, w, h })
    }

    /// Fills `to` from a staging texture of the same size.
    pub fn copy(self, from: &Staging, to: &Texture) -> Res {
        call!(self.0, device::UPDATE_TEXTURE, from.com.0 => Raw, to.com.0 => Raw)
    }

    pub fn full_viewport(self, [w, h]: [u32; 2]) -> Res {
        let v = Viewport { x: 0, y: 0, w, h, min_z: 0.0, max_z: 1.0 };
        call!(self.0, device::SET_VIEWPORT, &v => *const Viewport)
    }

    pub fn render_state(self, state: u32, value: u32) -> Res {
        call!(self.0, device::SET_RENDER_STATE, state => u32, value => u32)
    }

    pub fn stage_state(self, stage: u32, state: u32, value: u32) -> Res {
        call!(self.0, device::SET_TEXTURE_STAGE_STATE, stage => u32, state => u32, value => u32)
    }

    pub fn set_texture(self, stage: u32, texture: Option<&Texture>) -> Res {
        call!(self.0, device::SET_TEXTURE, stage => u32, texture.map_or(null_mut(), |t| t.com.0) => Raw)
    }

    /// Our kind of vertex, no shaders, and no vertex buffer.
    pub fn plain_vertices(self) -> Res {
        call!(self.0, device::SET_VERTEX_SHADER, VERTEX_FORMAT => u32)?;
        call!(self.0, device::SET_PIXEL_SHADER, 0 => u32)?;
        call!(self.0, device::SET_STREAM_SOURCE, 0 => u32, null_mut() => Raw, 0 => u32)
    }

    /// Draws every three vertices as a triangle. Direct3D copies them, and unsets the vertex buffer of stream 0.
    pub fn triangles(self, vertices: &[Vertex]) -> Res {
        let count = vertices.len() / 3;
        if count == 0 || count > MAX_TRIANGLES {
            return Err(INVALID);
        }
        call!(self.0, slot::DRAW_UP, TRIANGLES => u32, count as u32 => u32, vertices.as_ptr().cast() => *const c_void,
            size_of::<Vertex>() as u32 => u32)
    }

    /// Draws a picture of the game's interface with the states that the device has now.
    pub fn games_quad(self, quad: &Quad) -> Res {
        call!(self.0, slot::DRAW_UP, STRIP => u32, 2 => u32, quad.as_ptr().cast() => *const c_void,
            size_of::<Corner>() as u32 => u32)
    }

    /// Notes which states `f` sets, and to what, without setting them.
    pub fn record(self, f: impl FnOnce() -> Res) -> Res<Block> {
        call!(self.0, device::BEGIN_STATE_BLOCK)?;
        let set = f();
        let mut token = 0;
        call!(self.0, device::END_STATE_BLOCK, &mut token => *mut u32)?;
        let block = Block(token);
        match set {
            Ok(()) => Ok(block),
            Err(e) => {
                self.delete(block);
                Err(e)
            }
        }
    }

    /// Reads the device's present values of the block's states into the block.
    pub fn capture(self, block: &Block) -> Res {
        call!(self.0, device::CAPTURE_STATE_BLOCK, block.0 => u32)
    }

    pub fn apply(self, block: &Block) -> Res {
        call!(self.0, device::APPLY_STATE_BLOCK, block.0 => u32)
    }

    pub fn delete(self, block: Block) {
        // It only fails for a block that is not there, and then there is nothing left to free.
        let _ = call!(self.0, device::DELETE_STATE_BLOCK, block.0 => u32);
    }
}
