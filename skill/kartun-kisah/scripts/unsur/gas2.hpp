// Gas 2D resolusi tinggi untuk api, asap, uap, debu, tinta, kabut: grid MAC, MacCormack, multigrid, pembakaran, pusaran kecil.
// Satuan meter & detik, +y ke atas, lantai di y = 0, x = 0 di tengah. Tajam karena seluruh sel dipakai untuk bidang gambar.
#pragma once
#include "dasar.hpp"
struct Med2 { int nx = 0, ny = 0; f ox = .5f, oy = .5f; bool nol = false; vector<f> a;
  void buat(int x, int y, f p, f q, bool n = false) { nx = x; ny = y; ox = p; oy = q; nol = n; a.assign((size_t)x * y, 0.f); }
  inline size_t id(int i, int j) const { return (size_t)j * nx + i; } inline f& operator()(int i, int j) { return a[id(i, j)]; } inline f operator()(int i, int j) const { return a[id(i, j)]; }
  inline f s(f x, f y) const { x -= ox; y -= oy; if (nol && (x < -1 || x > nx || y > ny)) return 0; x = jepit(x, 0, nx - 1.001f); y = jepit(y, 0, ny - 1.001f); int i = (int)x, j = (int)y; f p = x - i, q = y - j; const f* b = &a[id(i, j)]; f c = b[0] + (b[1] - b[0]) * p, d = b[nx] + (b[nx + 1] - b[nx]) * p; return c + (d - c) * q; }
  inline f sb(f x, f y, f& lo, f& hi) const { x -= ox; y -= oy; if (nol && (x < -1 || x > nx || y > ny)) { lo = hi = 0; return 0; } x = jepit(x, 0, nx - 1.001f); y = jepit(y, 0, ny - 1.001f); int i = (int)x, j = (int)y; f p = x - i, q = y - j; const f* b = &a[id(i, j)]; f v0 = b[0], v1 = b[1], v2 = b[nx], v3 = b[nx + 1]; lo = min(min(v0, v1), min(v2, v3)); hi = max(max(v0, v1), max(v2, v3)); f c = v0 + (v1 - v0) * p, d = v2 + (v3 - v2) * p; return c + (d - c) * q; } };
struct Gas2 {
  int NX, NY, BX, BY; f DX, Lx, Ly, waktu = 0; Med2 u, v, T, F, A, B, D, Dt, t1, t2, bx, by, fx, fy, om; vector<uint8_t> hidup; struct Tk { int nx, ny; f h2; vector<f> p, r, e; }; vector<Tk> mg;
  f apung = 9, beratA = 0, beratB = 0, dingin = 1.1f, radiasi = 2.6f, laju = 4, pijar = 1.6f, jelaga = .5f, muai = 1, pusar = 6, gejolak = 0, skalaG = 6, redamV = .2f, hilangA = .1f, hilangB = .1f, gesekLantai = 3, sebarT = 0, kedip = 5, kacau = 0 /* m/s: turbulensi yang dibawa tumpahan, supaya gulungannya tidak seragam */, skalaK = 5; std::function<void(Gas2&, f, f)> tambahan;
  Gas2(f lx, f ly, f dx) { auto g = [&](f l) { return max(64, (int)std::ceil(l / dx / 64 - .02f) * 64); }; NX = g(lx); NY = g(ly); DX = dx; Lx = NX * dx; Ly = NY * dx; u.buat(NX + 1, NY, 0, .5f); v.buat(NX, NY + 1, .5f, 0); for (Med2* m : {&T, &F, &A, &B}) m->buat(NX, NY, .5f, .5f, true); for (Med2* m : {&D, &Dt, &bx, &by, &fx, &fy, &om}) m->buat(NX, NY, .5f, .5f); int x = NX, y = NY; f h = DX; while (true) { size_t n = (size_t)x * y; mg.push_back({x, y, h * h, vector<f>(n, 0.f), vector<f>(n, 0.f), vector<f>(n, 0.f)}); if (x % 2 || y % 2 || min(x, y) <= 4) break; x /= 2; y /= 2; h *= 2; } BX = NX / 16; BY = NY / 16; hidup.assign((size_t)BX * BY, 1); }
  inline V3 pos(int i, int j) const { return {(i + .5f) * DX - Lx / 2, (j + .5f) * DX, 0}; } inline V3 sel(V3 p) const { return {(p.x + Lx / 2) / DX, p.y / DX, 0}; } inline V3 kec(V3 c) const { return {u.s(c.x, c.y), v.s(c.x, c.y), 0}; }
  template <class Fn> void blok(Fn fn) {
#pragma omp parallel for schedule(dynamic, 1)
    for (int J = 0; J < BY; J++) for (int I = 0; I < BX; I++) if (hidup[(size_t)J * BX + I]) for (int j = J * 16; j < J * 16 + 16; j++) for (int i = I * 16; i < I * 16 + 16; i++) fn(i, j); }
  void tandai() { vector<uint8_t> h(hidup.size(), 0);
#pragma omp parallel for schedule(static)
    for (int J = 0; J < BY; J++) for (int I = 0; I < BX; I++) { bool y = false; for (int j = J * 16; j < J * 16 + 16 && !y; j += 3) for (int i = I * 16; i < I * 16 + 16; i += 3) { size_t q = T.id(i, j); if (T.a[q] > .003f || F.a[q] > .003f || A.a[q] > .003f || B.a[q] > .003f || std::fabs(u(i, j)) + std::fabs(v(i, j)) > .1f) { y = true; break; } } h[(size_t)J * BX + I] = y; }
    for (int J = 0; J < BY; J++) for (int I = 0; I < BX; I++) { bool y = false; for (int b = -1; b <= 1; b++) for (int a = -1; a <= 1; a++) { int p = I + a, q = J + b; if (p >= 0 && q >= 0 && p < BX && q < BY && h[(size_t)q * BX + p]) y = true; } hidup[(size_t)J * BX + I] = y; } }
  void adv(Med2& m, int s) { t1 = m; t2 = m; int di = s == 1, dj = s == 2; auto dst = [&](Med2& X, int i, int j) { int a = min(i, NX - 1), b = min(j, NY - 1); return s ? .5f * (X(a, b) + X(max(0, i - di), max(0, j - dj))) : X(a, b); };
    blok([&](int i, int j) { t2(i, j) = m.s(i + m.ox - dst(bx, i, j), j + m.oy - dst(by, i, j)); });
    blok([&](int i, int j) { f x = i + m.ox, y = j + m.oy, lo, hi, b = t2.s(x - dst(fx, i, j), y - dst(fy, i, j)), a = t2(i, j), c = a + .5f * (m(i, j) - b); m.sb(x - dst(bx, i, j), y - dst(by, i, j), lo, hi); t1(i, j) = c < lo ? lo : c > hi ? hi : c; }); m.a.swap(t1.a); }
  void halusk(Tk& t, int n) { const int X = t.nx, Y = t.ny; f* p = t.p.data(); const f* r = t.r.data(); for (int it = 0; it < n; it++) for (int c = 0; c < 2; c++) {
#pragma omp parallel for schedule(static) if (Y > 60)
      for (int j = 0; j < Y; j++) { f* q = p + (size_t)j * X; const f* g = r + (size_t)j * X; const f *dn = j ? q - X : nullptr, *up = j < Y - 1 ? q + X : nullptr; f d0 = 4.f - (j == 0) + (j == Y - 1); for (int i = (j + c) & 1; i < X; i += 2) { f id = 1 / (d0 + (i == 0) + (i == X - 1)); f s = (i ? q[i - 1] : 0) + (i < X - 1 ? q[i + 1] : 0) + (dn ? dn[i] : 0) + (up ? up[i] : 0); q[i] = (s - g[i] * t.h2) * id; } } } }
  void siklus(size_t l) { Tk& t = mg[l]; if (l + 1 == mg.size()) { halusk(t, 30); return; } halusk(t, 2); Tk& c = mg[l + 1]; const int X = t.nx, Y = t.ny;
#pragma omp parallel for schedule(static) if (Y > 60)
    for (int j = 0; j < Y; j++) for (int i = 0; i < X; i++) { const f* p = t.p.data() + (size_t)j * X + i; f s = (i ? p[-1] : 0) + (i < X - 1 ? p[1] : 0) + (j ? p[-X] : 0) + (j < Y - 1 ? p[X] : 0); t.e[(size_t)j * X + i] = t.r[(size_t)j * X + i] - (s - (4.f - (j == 0) + (j == Y - 1) + (i == 0) + (i == X - 1)) * p[0]) / t.h2; }
    std::fill(c.p.begin(), c.p.end(), 0.f);
#pragma omp parallel for schedule(static) if (Y > 60)
    for (int j = 0; j < c.ny; j++) for (int i = 0; i < c.nx; i++) { const f* e = t.e.data() + (size_t)2 * j * X + 2 * i; c.r[(size_t)j * c.nx + i] = .25f * (e[0] + e[1] + e[X] + e[X + 1]); }
    siklus(l + 1);
#pragma omp parallel for schedule(static) if (Y > 60)
    for (int j = 0; j < Y; j++) for (int i = 0; i < X; i++) { int I = i / 2, J = j / 2, a = i & 1 ? 1 : -1, b = j & 1 ? 1 : -1; auto P = [&](int x, int y) -> f { f m = 1; if (y < 0) y = 0; if (x < 0) { x = 0; m = -m; } if (x >= c.nx) { x = c.nx - 1; m = -m; } if (y >= c.ny) { y = c.ny - 1; m = -m; } return m * c.p[(size_t)y * c.nx + x]; }; t.p[(size_t)j * X + i] += (9 * P(I, J) + 3 * (P(I + a, J) + P(I, J + b)) + P(I + a, J + b)) / 16.f; }
    halusk(t, 2); }
  void proyeksi(int n = 3) { Tk& t = mg[0]; f id = 1 / DX;
#pragma omp parallel for schedule(static)
    for (int j = 0; j < NY; j++) for (int i = 0; i < NX; i++) { if (!j) v(i, 0) = 0; t.r[T.id(i, j)] = (u(i + 1, j) - u(i, j) + v(i, j + 1) - (j ? v(i, j) : 0)) * id - D(i, j); }
    for (int q = 0; q < n; q++) siklus(0); const f* p = t.p.data();
#pragma omp parallel for schedule(static)
    for (int j = 0; j < NY; j++) { const f* q = p + (size_t)j * NX; for (int i = 0; i <= NX; i++) u(i, j) -= ((i < NX ? q[i] : -q[NX - 1]) - (i ? q[i - 1] : -q[0])) * id; for (int i = 0; i < NX; i++) if (j) v(i, j) -= (q[i] - q[i - NX]) * id; }
    for (int i = 0; i < NX; i++) v(i, NY) += 2 * p[(size_t)(NY - 1) * NX + i] * id; }
  void langkah(f dt) { tandai(); D.a.swap(Dt.a); std::fill(Dt.a.begin(), Dt.a.end(), 0.f); f ea = std::exp(-hilangA * dt), eb = std::exp(-hilangB * dt);
    blok([&](int i, int j) { size_t q = T.id(i, j); f &t = T.a[q], &b = F.a[q]; if (b > 1e-4f) { f r = min(b, laju * dt * halus(.05f, .3f, t) * (.35f + b)); b -= r; t += r * pijar; A.a[q] += r * jelaga; D.a[q] += r / dt * muai; } t = max(0.f, t - dt * (dingin * t * .5f + radiasi * t * t * t)); if (t < 1e-4f) t = 0; A.a[q] *= ea; B.a[q] *= eb; });
    blok([&](int i, int j) { if (!j) return; f t = .5f * (T(i, j) + T(i, j - 1)), a = .5f * (A(i, j) + A(i, j - 1)), b = .5f * (B(i, j) + B(i, j - 1)); v(i, j) += dt * (apung * min(t, 1.6f) - beratA * a - beratB * b); });
    blok([&](int i, int j) { int a = min(i + 1, NX - 1), b = max(i - 1, 0), c = min(j + 1, NY - 1), d = max(j - 1, 0); om(i, j) = (.5f * (v(a, j) + v(a, j + 1) - v(b, j) - v(b, j + 1)) - .5f * (u(i, c) + u(i + 1, c) - u(i, d) - u(i + 1, d))) * .5f / DX; });
    f wk = waktu, rd = std::exp(-redamV * dt), gl = std::exp(-gesekLantai * dt);
    blok([&](int i, int j) { if (i < 1 || j < 1 || i > NX - 2 || j > NY - 2) return; f nx = std::fabs(om(i + 1, j)) - std::fabs(om(i - 1, j)), ny = std::fabs(om(i, j + 1)) - std::fabs(om(i, j - 1)), l = std::sqrt(nx * nx + ny * ny) + 1e-3f; f k = pusar * DX * dt * jepit(om(i, j), -120, 120) / l; f gx = ny * k, gy = -nx * k; size_t q = T.id(i, j); f isi = min(1.f, (T.a[q] + F.a[q] + A.a[q] + B.a[q]) * 2.f);
      if (gejolak > 0 && isi > .02f) { f X = i * DX, Y = j * DX, e = .12f, amp = gejolak * isi * dt / (2 * e); for (int o = 0; o < 3; o++) { f s = skalaG * (1 << o), x = X * s + o * 31, y = Y * s - wk * 1.6f * s * .4f, z = wk * (2.2f + 2 * o) + o * 9; gx += (ns(x, y + e, z) - ns(x, y - e, z)) * amp; gy -= (ns(x + e, y, z) - ns(x - e, y, z)) * amp; } }
      u(i, j) = (u(i, j) + gx) * rd; v(i, j) = (v(i, j) + gy) * rd; if (j < 3) u(i, j) *= gl; });
    if (tambahan) tambahan(*this, waktu, dt); proyeksi(); f s = dt / DX;
    blok([&](int i, int j) { f x = i + .5f, y = j + .5f; V3 a = kec({x, y}); for (int q = 0; q < 2; q++) { f g = q ? -s : s; V3 b = kec({x - a.x * g * .5f, y - a.y * g * .5f}); (q ? fx : bx)(i, j) = b.x * g; (q ? fy : by)(i, j) = b.y * g; } });
    for (Med2* m : {&T, &F, &A, &B}) adv(*m, 0); adv(u, 1); adv(v, 2); waktu += dt; }
  /** Tuang bahan pada kapsul a-b yang bergerak; tepi berderau agar tidak mulus. */
  void tuang(V3 a, V3 b, f r, V3 vel, f panas, f bakar, f asapA, f asapB, f kuatV = 1, f derau = .6f, f skala = 9, f benih = 0, f serat = 0, f rapat = 9, f celah = 0) { V3 lo = sel({min(a.x, b.x) - r * 1.6f, min(a.y, b.y) - r * 1.6f}), hi = sel({max(a.x, b.x) + r * 1.6f, max(a.y, b.y) + r * 1.6f}), d = b - a; d.z = 0; f dd = d.x * d.x + d.y * d.y + 1e-9f, wk = waktu;
#pragma omp parallel for schedule(dynamic, 8)
    for (int j = max(0, (int)lo.y); j <= min(NY - 1, (int)hi.y); j++) for (int i = max(0, (int)lo.x); i <= min(NX - 1, (int)hi.x); i++) { V3 p = pos(i, j); f qx = p.x - a.x, qy = p.y - a.y, s = jepit((qx * d.x + qy * d.y) / dd), e = std::hypot(qx - d.x * s, qy - d.y * s), n = fbm(p.x * skala + benih, p.y * skala + 7, wk * 6 + benih, 4), m = 1 - halus(r * .5f, r * 1.15f, e + (n - .45f) * r * 2.2f * derau); if (m <= .001f) continue; size_t id = T.id(i, j); f gr = 1; if (serat > 0) { f z = fbm(s * rapat * std::sqrt(dd) * 3 + benih * 3, wk * kedip + benih, e * 9, 4); gr = mix(1.f, halus(.30f + .14f * celah, .64f - .10f * celah, z) * 1.35f, serat); } T.a[id] = max(T.a[id], panas * m * gr); F.a[id] = max(F.a[id], bakar * m * (.5f + n) * gr); A.a[id] = max(A.a[id], asapA * m * (.5f + n) * gr); B.a[id] = max(B.a[id], asapB * m * (.5f + n) * gr); f c = kuatV * m, g = .75f + .55f * n, ux = vel.x * g, uy = vel.y * g; if (kacau > 0) { f X = p.x * skalaK + benih, Y = p.y * skalaK, z = wk * 3 + benih, ee = .15f; for (int o = 0; o < 2; o++) { f k = kacau * (o ? .55f : 1.f) / (2 * ee); ux += (ns(X, Y + ee, z) - ns(X, Y - ee, z)) * k; uy -= (ns(X + ee, Y, z) - ns(X - ee, Y, z)) * k; X = X * 2.3f + 7; Y = Y * 2.3f + 3; } } u(i, j) = mix(u(i, j), ux, c); u(i + 1, j) = mix(u(i + 1, j), ux, c); v(i, j) = mix(v(i, j), uy, c); v(i, j + 1) = mix(v(i, j + 1), uy, c); } }
};
/** Ubin 2x2 satu frame: [panas, asap A; asap B, cahaya atas]. */
struct LukisGas { int W, H; f lebar, tengahY, kA = 6, kB = 6, kT = 1, serap = 4; V3 arah{-.45f, .9f, 0}; vector<uint8_t> o; double cx = 0, cy = 0, ce = 0; vector<f> L;
  LukisGas(int w, int h, f lb, f ty) : W(w), H(h), lebar(lb), tengahY(ty), o((size_t)w * h * 4) {}
  void gambar(Gas2& g) { double sx = 0, sy = 0, se = 0; f px = lebar / W, atas = tengahY + lebar * H / W * .5f; L.assign((size_t)W * H, 0.f); vector<f> S((size_t)W * H); auto B8 = [](f v) { return (uint8_t)(jepit(v) * 255 + .5f); };
#pragma omp parallel for schedule(static) reduction(+ : sx, sy, se)
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { V3 c = g.sel({(x + .5f - W * .5f) * px, atas - (y + .5f) * px}); f t = 0, a = 0, b = 0; if (c.y >= 0) { t = g.T.s(c.x, c.y); a = g.A.s(c.x, c.y); b = g.B.s(c.x, c.y); } size_t q = (size_t)y * W + x; f da = a * kA, db = b * kB; S[q] = da + db + t * .15f; size_t lb = (size_t)2 * W; o[(size_t)y * lb + x] = B8(t * kT * .66f); o[(size_t)y * lb + W + x] = B8(1 - std::exp(-da)); o[((size_t)y + H) * lb + x] = B8(1 - std::exp(-db)); f e = t * t * t; if (e > .01f) { sx += e * x; sy += e * y; se += e; } }
    if (se > 0) { cx = (sx / se - W * .5f) * px; cy = atas - sy / se * px; ce = se * px * px; }
    // bayangan sendiri: jumlah kepekatan searah cahaya, satu sapuan dari atas ke bawah
    f k = arah.x / arah.y; for (int y = 0; y < H; y++) {
#pragma omp simd
      for (int x = 1; x < W - 1; x++) { f fx = jepit(x + k, 0, W - 1.01f); int i = (int)fx; f p = fx - i; const f *l = y ? &L[(size_t)(y - 1) * W] : &L[0], *s = y ? &S[(size_t)(y - 1) * W] : &S[0]; L[(size_t)y * W + x] = y ? ((l[i] + s[i] * px * serap) * (1 - p) + (l[i + 1] + s[i + 1] * px * serap) * p) * .996f : 0; } }
#pragma omp parallel for schedule(static)
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) o[((size_t)y + H) * 2 * W + W + x] = B8(.78f * std::exp(-L[(size_t)y * W + x]) + .22f * std::exp(-L[(size_t)y * W + x] * .2f)); }
};
inline void simpanL(const std::string& nm, const vector<uint8_t>& d, int W, int H) { FILE* o = fopen(nm.c_str(), "wb"); fprintf(o, "P5\n%d %d\n255\n", W, H); fwrite(d.data(), 1, d.size(), o); fclose(o); }
