// bake: one Recast compact heightfield from a triangle soup (SPEC-v1.md 6.3). Build-time tool, never shipped.
//
// Usage: bake <in.rmts> <out.rmsp>
//
// In (little endian): "RMTS", u32 version 1, u32 nverts, u32 ntris, f32 bmin[3], f32 bmax[3] (Recast axes:
// x east, y up, z north), f32 cs, f32 ch, f32 agent_height, f32 climb, then f32 verts[nverts*3], i32
// tris[ntris*3], u8 areas[ntris] (0 blocks, 1 floor, 3 water).
//
// Out: "RMSP", u32 version 1, i32 width, i32 height (cells along x and z), f32 bmin[3], f32 cs, f32 ch,
// u32 nspans, u32 nobst, then per-field arrays:
//   spans:     i32 cell i[n], i32 cell j[n], u16 y[n] (floor, in ch units above bmin.y), u8 h[n] (headroom,
//              in ch units), u8 area[n], i32 nbr[n*4] (span index of the linked neighbour in each Recast
//              direction 0 -x, 1 +z, 2 +x, 3 -z, or -1)
//   obstacles: i32 cell i[m], i32 cell j[m], u16 bottom[m], u16 top[m]: every area-0 span of the solid
//              heightfield after the filters and before compaction, unclipped (6.4 reads wall heights here).
//
// Only the Recast calls up to the compact heightfield are used: rasterize with area ids, filter low-hanging
// obstacles, filter spans with too little headroom, compact. No regions, contours or polymesh. Agent radius 0
// and no ledge filter: we want the true edge.
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <vector>

#include "Recast.h"

namespace {

template <typename T>
bool readv(FILE* f, T* p, size_t n) { return fread(p, sizeof(T), n, f) == n; }

template <typename T>
void writev(FILE* f, const T* p, size_t n) { if (n) fwrite(p, sizeof(T), n, f); }

int fail(const char* msg) {
	fprintf(stderr, "bake: %s\n", msg);
	return 1;
}

}  // namespace

int main(int argc, char** argv) {
	if (argc != 3) return fail("usage: bake <in.rmts> <out.rmsp>");
	FILE* in = fopen(argv[1], "rb");
	if (!in) return fail("cannot open input");
	char magic[4];
	uint32_t version, nverts, ntris;
	float bmin[3], bmax[3], cs, ch, agentHeight, climb;
	if (!readv(in, magic, 4) || memcmp(magic, "RMTS", 4) != 0) return fail("not an RMTS file");
	if (!readv(in, &version, 1) || version != 1) return fail("unsupported RMTS version");
	if (!readv(in, &nverts, 1) || !readv(in, &ntris, 1) || !readv(in, bmin, 3) || !readv(in, bmax, 3) ||
	    !readv(in, &cs, 1) || !readv(in, &ch, 1) || !readv(in, &agentHeight, 1) || !readv(in, &climb, 1))
		return fail("short header");
	std::vector<float> verts(size_t(nverts) * 3);
	std::vector<int> tris(size_t(ntris) * 3);
	std::vector<unsigned char> areas(ntris);
	if (!readv(in, verts.data(), verts.size()) || !readv(in, tris.data(), tris.size()) ||
	    !readv(in, areas.data(), areas.size()))
		return fail("short body");
	fclose(in);

	rcContext ctx(false);
	int width = 0, height = 0;
	rcCalcGridSize(bmin, bmax, cs, &width, &height);
	const int walkableHeight = int(std::ceil(agentHeight / ch));
	const int walkableClimb = int(std::floor(climb / ch));

	rcHeightfield* hf = rcAllocHeightfield();
	if (!hf || !rcCreateHeightfield(&ctx, *hf, width, height, bmin, bmax, cs, ch)) return fail("heightfield alloc");
	if (!rcRasterizeTriangles(&ctx, verts.data(), int(nverts), tris.data(), areas.data(), int(ntris), *hf,
	                          walkableClimb))
		return fail("rasterize");
	rcFilterLowHangingWalkableObstacles(&ctx, walkableClimb, *hf);
	rcFilterWalkableLowHeightSpans(&ctx, walkableHeight, *hf);

	std::vector<int32_t> oi, oj;
	std::vector<uint16_t> ob, ot;
	for (int j = 0; j < height; ++j)
		for (int i = 0; i < width; ++i)
			for (const rcSpan* s = hf->spans[i + j * width]; s; s = s->next)
				if (s->area == RC_NULL_AREA) {
					oi.push_back(i);
					oj.push_back(j);
					ob.push_back(uint16_t(s->smin));
					ot.push_back(uint16_t(s->smax));
				}

	rcCompactHeightfield* chf = rcAllocCompactHeightfield();
	if (!chf || !rcBuildCompactHeightfield(&ctx, walkableHeight, walkableClimb, *hf, *chf)) return fail("compact");
	rcFreeHeightField(hf);

	const size_t n = size_t(chf->spanCount);
	std::vector<int32_t> si(n), sj(n), nbr(n * 4, -1);
	std::vector<uint16_t> sy(n);
	std::vector<uint8_t> sh(n), sa(n);
	for (int j = 0; j < height; ++j)
		for (int i = 0; i < width; ++i) {
			const rcCompactCell& c = chf->cells[i + j * width];
			for (unsigned k = c.index, e = c.index + c.count; k < e; ++k) {
				const rcCompactSpan& s = chf->spans[k];
				si[k] = i;
				sj[k] = j;
				sy[k] = s.y;
				sh[k] = uint8_t(s.h);
				sa[k] = chf->areas[k];
				for (int d = 0; d < 4; ++d) {
					const int con = rcGetCon(s, d);
					if (con == RC_NOT_CONNECTED) continue;
					const int ni = i + rcGetDirOffsetX(d), nj = j + rcGetDirOffsetY(d);
					nbr[k * 4 + d] = int32_t(chf->cells[ni + nj * width].index + con);
				}
			}
		}
	rcFreeCompactHeightfield(chf);

	FILE* out = fopen(argv[2], "wb");
	if (!out) return fail("cannot open output");
	const uint32_t ver = 1, ns = uint32_t(n), no = uint32_t(oi.size());
	fwrite("RMSP", 1, 4, out);
	writev(out, &ver, 1);
	writev(out, &width, 1);
	writev(out, &height, 1);
	writev(out, bmin, 3);
	writev(out, &cs, 1);
	writev(out, &ch, 1);
	writev(out, &ns, 1);
	writev(out, &no, 1);
	writev(out, si.data(), n);
	writev(out, sj.data(), n);
	writev(out, sy.data(), n);
	writev(out, sh.data(), n);
	writev(out, sa.data(), n);
	writev(out, nbr.data(), n * 4);
	writev(out, oi.data(), oi.size());
	writev(out, oj.data(), oj.size());
	writev(out, ob.data(), ob.size());
	writev(out, ot.data(), ot.size());
	fclose(out);
	fprintf(stderr, "bake: %dx%d cells, %u spans, %u obstacle spans\n", width, height, ns, no);
	return 0;
}
