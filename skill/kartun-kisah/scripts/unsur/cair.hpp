// Simulasi cairan APIC (partikel + grid) dan pelukisnya: normal, ketebalan, buih. Ruang dunia sama dengan gas.hpp.
#pragma once
#include "dasar.hpp"
struct Acak { uint32_t s; Acak(uint32_t b = 7) : s(b * 2654435761u + 1) {} f operator()() { s ^= s << 13; s ^= s >> 17; s ^= s << 5; return (s & 0xffffff) / 16777216.f; } };
struct Butir { V3 p, v, cx, cy, cz; f buih, umur, garis = 0, panas = 0; };
struct Cair {
  int NX, NY, NZ; f DX, Lx, Ly, Lz; vector<f> u, v, w, mu, mv, mw; vector<int> isi, no; vector<Butir> P; Acak R{11}; size_t maks = 900000; f umurS = 0; f g = 9.8f, padat = 7, kental = 0, pantul = .15f, gesek = .4f; V3 lo, hi;
  std::function<bool(Butir&, f)> aturan; // ubah butir per langkah; false = hapus
  struct Baris { int c, n[6]; f d; }; vector<Baris> S; vector<f> x, r, z, q, d, b;
  Cair(f lx, f ly, f lz, f dx) { DX = dx; NX = lx / dx + 1; NY = ly / dx + 1; NZ = lz / dx + 1; Lx = NX * dx; Ly = NY * dx; Lz = NZ * dx; size_t n = (size_t)(NX + 1) * (NY + 1) * (NZ + 1); for (auto* a : {&u, &v, &w, &mu, &mv, &mw}) a->assign(n, 0.f); isi.assign(n, 0); no.assign(n, -1); }
  inline size_t id(int i, int j, int k) const { return ((size_t)k * (NY + 1) + j) * (NX + 1) + i; }
  inline V3 sel(V3 p) const { return {(p.x + Lx / 2) / DX, p.y / DX, (p.z + Lz / 2) / DX}; }
  /** Semburan silinder: pusat, arah, jari-jari, laju, kekacauan. */
  void semprot(V3 a, V3 arah, f rad, f laju, f dt, f kacau, f isiF = 1, f panas = 0) { arah = nrm(arah); V3 s = nrm(cross(arah, {0.13f, 1, 0.07f})), t = cross(s, arah); f vol = 3.14159f * rad * rad * laju * dt; int n = (int)(vol / (DX * DX * DX) * padat * isiF + R()); for (int i = 0; i < n; i++) { f an = R() * 6.28318f, rr = std::sqrt(R()) * rad; V3 p = a + s * (std::cos(an) * rr) + t * (std::sin(an) * rr) + arah * (R() * laju * dt); f h = rr / rad; if (P.size() >= maks) return; V3 tr{fbm(p.x * 9 + 3, p.y * 9 + an, p.z * 9 + (f)P.size() * 1e-5f, 2) - .38f, fbm(p.y * 9, p.z * 9, p.x * 9 + 31, 2) - .38f, fbm(p.z * 9, p.x * 9 + 77, p.y * 9, 2) - .38f}; Butir q; q.p = p; q.v = arah * (laju * (1 - .16f * h * h)) + tr * (kacau * laju * 1.6f) + (s * std::cos(an) + t * std::sin(an)) * (kacau * laju * .22f * h * R()); q.buih = .06f * h; q.umur = 0; q.panas = panas * mix(.50f, 1.12f, halus(.28f, .62f, fbm(an * 1.3f + a.x * 5, umurS * 7, rr / rad * 2, 3))); q.garis = halus(.52f, .60f, fbm(an * 1.6f + 3, h * 4, (f)a.x * 3 + umurS * 3, 3)); P.push_back(q); } }
  void langkah(f dt) {
    umurS += dt; if (P.empty()) return; size_t n = P.size();
    // urutkan menurut lapisan z agar bisa paralel tanpa tabrakan
    static vector<int> kunci, awal; static vector<Butir> Q; kunci.resize(n); int NS = NZ / 4 + 2; awal.assign(NS + 1, 0); lo = {1e9f, 1e9f, 1e9f}; hi = {-1e9f, -1e9f, -1e9f}; size_t m = 0;
    for (size_t i = 0; i < n; i++) { Butir& a = P[i]; if (aturan && !aturan(a, dt)) continue; if (std::fabs(a.p.x) > Lx / 2 - 2 * DX || std::fabs(a.p.z) > Lz / 2 - 2 * DX || a.p.y > Ly - 2 * DX || a.p.y < 0 || !(a.p.x == a.p.x)) continue; if (m != i) P[m] = a; m++; } P.resize(m); n = m; if (!n) return; for (size_t i = 0; i < n; i++) { V3 c = sel(P[i].p); int s = (int)c.z / 4; kunci[i] = s; awal[s + 1]++; lo = {min(lo.x, c.x), min(lo.y, c.y), min(lo.z, c.z)}; hi = {max(hi.x, c.x), max(hi.y, c.y), max(hi.z, c.z)}; }
    for (int s = 0; s < NS; s++) awal[s + 1] += awal[s]; Q.resize(n); { vector<int> o(awal.begin(), awal.end() - 1); for (size_t i = 0; i < n; i++) Q[o[kunci[i]]++] = P[i]; } P.swap(Q);
    int i0 = max(0, (int)lo.x - 2), i1 = min(NX, (int)hi.x + 3), j0 = max(0, (int)lo.y - 2), j1 = min(NY, (int)hi.y + 3), k0 = max(0, (int)lo.z - 2), k1 = min(NZ, (int)hi.z + 3); size_t lb = i1 - i0 + 1;
#pragma omp parallel for schedule(static)
    for (int k = k0; k <= k1; k++) for (int j = j0; j <= j1; j++) { size_t q0 = id(i0, j, k); for (vector<f>* a : {&u, &v, &w, &mu, &mv, &mw}) std::memset(a->data() + q0, 0, lb * 4); std::memset(isi.data() + q0, 0, lb * 4); std::fill(no.begin() + q0, no.begin() + q0 + lb, -1); }
    auto sebar = [&](vector<f>& a, vector<f>& ma, V3 c, f val, V3 C) { int i = (int)c.x, j = (int)c.y, k = (int)c.z; f p = c.x - i, q = c.y - j, r_ = c.z - k; for (int dk = 0; dk < 2; dk++) for (int dj = 0; dj < 2; dj++) for (int di = 0; di < 2; di++) { f wt = (di ? p : 1 - p) * (dj ? q : 1 - q) * (dk ? r_ : 1 - r_); size_t t = id(i + di, j + dj, k + dk); a[t] += wt * (val + (C.x * (di - p) + C.y * (dj - q) + C.z * (dk - r_)) * DX); ma[t] += wt; } };
    for (int gil = 0; gil < 2; gil++) {
#pragma omp parallel for schedule(dynamic, 1)
      for (int s = gil; s < NS; s += 2) for (int i = awal[s]; i < awal[s + 1]; i++) { Butir& a = P[i]; V3 c = sel(a.p); isi[id((int)c.x, (int)c.y, (int)c.z)]++; sebar(u, mu, {c.x, max(0.f, c.y - .5f), c.z - .5f}, a.v.x, a.cx); sebar(v, mv, {c.x - .5f, c.y, c.z - .5f}, a.v.y, a.cy); sebar(w, mw, {c.x - .5f, max(0.f, c.y - .5f), c.z}, a.v.z, a.cz); } }
    S.clear();
#pragma omp parallel for schedule(static)
    for (int k = k0; k <= k1; k++) for (int j = j0; j <= j1; j++) for (int i = i0; i <= i1; i++) { size_t q = id(i, j, k); if (mu[q] > 0) u[q] /= mu[q]; if (mv[q] > 0) v[q] = v[q] / mv[q] - g * dt; if (mw[q] > 0) w[q] /= mw[q]; if (j == 0) v[q] = 0; }
    for (int k = k0; k < k1; k++) for (int j = j0; j < j1; j++) for (int i = i0; i < i1; i++) { size_t q = id(i, j, k); if (isi[q]) { no[q] = S.size(); Baris a; a.c = q; S.push_back(a); } }
    const size_t sy = NX + 1, sz = sy * (NY + 1); int ns_ = S.size(); for (auto* a : {&x, &r, &z, &q, &d}) a->assign(ns_, 0.f);
#pragma omp parallel for schedule(static)
    for (int s = 0; s < ns_; s++) { Baris& a = S[s]; size_t c = a.c; int j = (c / sy) % (NY + 1); a.n[0] = no[c - 1]; a.n[1] = no[c + 1]; a.n[2] = j ? no[c - sy] : -1; a.n[3] = no[c + sy]; a.n[4] = no[c - sz]; a.n[5] = no[c + sz]; a.d = j ? 6 : 5; f div = (u[c + 1] - u[c] + v[c + sy] - v[c] + w[c + sz] - w[c]); f lebih = max(0.f, isi[c] / padat - 1.6f); r[s] = -div + min(lebih, 2.f) * .12f * DX / dt * .25f; }
    { // gradien konjugat, prasyarat Jacobi
      double rz = 0, r0 = 0;
#pragma omp parallel for reduction(+ : rz, r0)
      for (int s = 0; s < ns_; s++) { z[s] = r[s] / S[s].d; d[s] = z[s]; rz += (double)r[s] * z[s]; r0 += (double)r[s] * r[s]; }
      for (int it = 0; it < 70 && r0 > 1e-12; it++) { double dq = 0;
#pragma omp parallel for reduction(+ : dq) schedule(static)
        for (int s = 0; s < ns_; s++) { const Baris& a = S[s]; f t = a.d * d[s]; for (int e = 0; e < 6; e++) if (a.n[e] >= 0) t -= d[a.n[e]]; q[s] = t; dq += (double)t * d[s]; }
        f al = rz / (dq + 1e-30); double rn = 0, rr = 0;
#pragma omp parallel for reduction(+ : rn, rr) schedule(static)
        for (int s = 0; s < ns_; s++) { x[s] += al * d[s]; r[s] -= al * q[s]; z[s] = r[s] / S[s].d; rn += (double)r[s] * z[s]; rr += (double)r[s] * r[s]; }
        if (rr < r0 * 1e-5) break; f be = rn / rz; rz = rn;
#pragma omp parallel for schedule(static)
        for (int s = 0; s < ns_; s++) d[s] = z[s] + be * d[s]; } }
#pragma omp parallel for schedule(static)
    for (int k = k0 + 1; k < k1; k++) for (int j = j0; j < j1; j++) for (int i = i0 + 1; i < i1; i++) { size_t c = id(i, j, k); int a = no[c]; f p = a >= 0 ? x[a] : 0; int l = no[c - 1], b = j ? no[c - sy] : -1, e = no[c - sz]; if (a >= 0 || l >= 0) u[c] -= p - (l >= 0 ? x[l] : 0); if (j && (a >= 0 || b >= 0)) v[c] -= p - (b >= 0 ? x[b] : 0); if (a >= 0 || e >= 0) w[c] -= p - (e >= 0 ? x[e] : 0); }
    auto ambil = [&](const vector<f>& a, V3 c, V3& C) { int i = (int)c.x, j = (int)c.y, k = (int)c.z; f p = c.x - i, q_ = c.y - j, r_ = c.z - k; const f* t = a.data() + id(i, j, k); f v000 = t[0], v100 = t[1], v010 = t[sy], v110 = t[sy + 1], v001 = t[sz], v101 = t[sz + 1], v011 = t[sz + sy], v111 = t[sz + sy + 1]; f a0 = mix(v000, v100, p), a1 = mix(v010, v110, p), b0 = mix(v001, v101, p), b1 = mix(v011, v111, p); f id_ = 1 / DX; C.x = id_ * mix(mix(v100 - v000, v110 - v010, q_), mix(v101 - v001, v111 - v011, q_), r_); C.y = id_ * mix(a1 - a0, b1 - b0, r_); C.z = id_ * mix(b0 - a0, b1 - a1, q_); return mix(mix(a0, a1, q_), mix(b0, b1, q_), r_); };
    f kt = std::exp(-kental * dt);
#pragma omp parallel for schedule(static)
    for (size_t i = 0; i < n; i++) { Butir& a = P[i]; V3 c = sel(a.p), old = a.v; int tet = 0; for (int e = 0; e < 7; e++) { static const int o[7][3] = {{0, 0, 0}, {1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}}; int I = (int)c.x + o[e][0], J = max(0, (int)c.y + o[e][1]), K = (int)c.z + o[e][2]; tet += isi[id(I, J, K)]; }
      if (tet < 7) { a.v.y -= g * dt; a.cx = a.cy = a.cz = {}; a.buih = min(1.f, a.buih + dt * 2.0f); } // butir lepas: terbang bebas
      else { V3 q_; q_.x = ambil(u, {c.x, max(0.f, c.y - .5f), c.z - .5f}, a.cx); q_.y = ambil(v, {c.x - .5f, c.y, c.z - .5f}, a.cy); q_.z = ambil(w, {c.x - .5f, max(0.f, c.y - .5f), c.z}, a.cz); if (kental > 0) { a.cx = a.cx * kt; a.cy = a.cy * kt; a.cz = a.cz * kt; } a.v = q_; f ub = len(a.v - old); a.buih = jepit(a.buih + (ub > 1.6f ? (ub - 1.6f) * .05f : 0) + (tet < 12 ? dt * .5f : -dt * 1.6f)); }
      a.p = a.p + a.v * dt; a.umur += dt; if (a.p.y < .2f * DX) { a.p.y = .2f * DX + R_(i) * .1f * DX; if (a.v.y < 0) a.v.y *= -pantul; a.v.x *= 1 - gesek * dt * 6; a.v.z *= 1 - gesek * dt * 6; } }
  }
  static inline f R_(size_t i) { return ((i * 2654435761u) >> 16 & 0xffff) / 65536.f; }
};
/** Lukis cairan dari samping. Ubin 2x2: [normal x, normal y; tebal, buih+percik]. panas=true: ubin buih berisi suhu (lava). */
struct LukisCair {
  int W, H; f jarak, tengahY, lebar, rad = 1.15f, padatBagi = 3.4f, kTebal = 6; bool panas = false; vector<uint8_t> o; vector<f> Z, Z2, T, F, S, G; double cx = 0, cy = 0; size_t nb = 0;
  LukisCair(int w, int h, f lb, f ty, f jr = 6) : W(w), H(h), jarak(jr), tengahY(ty), lebar(lb), o((size_t)w * h * 4) {}
  void gambar(Cair& c, f rana = 1 / 80.f) {
    size_t N = (size_t)W * H; int nt = omp_get_max_threads(); static vector<vector<f>> zz, tt, ff, ss, gg; for (auto* v : {&zz, &tt, &ff, &ss, &gg}) v->resize(nt); f skl = W / lebar; cx = cy = 0; nb = c.P.size(); for (auto& q : c.P) { cx += q.p.x; cy += q.p.y; } if (nb) { cx /= nb; cy /= nb; }
#pragma omp parallel
    { int t_ = omp_get_thread_num(); auto &z = zz[t_], &t = tt[t_], &fo = ff[t_], &sp = ss[t_], &ga = gg[t_]; z.assign(N, 1e9f); for (auto* v : {&t, &fo, &sp, &ga}) v->assign(N, 0.f);
#pragma omp for schedule(static)
      for (size_t i = 0; i < c.P.size(); i++) { const Butir& q = c.P[i]; f dz = jarak - q.p.z, k = skl * jarak / dz; f x = W * .5f + q.p.x * k, y = H * .5f - (q.p.y - tengahY) * k; V3 s = c.sel(q.p); int I = s.x, J = s.y, K = s.z, tet = 0; if (I < 1 || K < 1 || I >= c.NX - 1 || K >= c.NZ - 1 || J >= c.NY - 1) continue; for (int e = 0; e < 7; e++) { static const int o7[7][3] = {{0, 0, 0}, {1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}}; tet += c.isi[c.id(I + o7[e][0], max(0, J + o7[e][1]), K + o7[e][2])]; }
        f R = c.DX * rad * k, un = Cair::R_(i * 7 + 3); bool lepas = tet < 7; if (lepas && un > .80f) { R *= .34f + .5f * (un - .80f) * 5 * Cair::R_(i * 13 + 1); lepas = R < 1.4f; } if (lepas) { if (q.umur < .07f || (!panas && un < .80f)) continue; // butir lepas: goresan pendek searah gerak; sebagian besar menjadi tetes bulat mengilap
          f vx = q.v.x * k * rana, vy = -q.v.y * k * rana, l = std::sqrt(vx * vx + vy * vy), rr = max(.5f, c.DX * .22f * k * (.35f + 1.2f * std::pow(Cair::R_(i), 3.f))); int n = max(1, min(60, (int)(l / (rr * .8f)) + 1)); f am = min(1.f, .35f + 1.1f * rr / (rr + l * .3f)); for (int e = 0; e < n; e++) { f u = n > 1 ? (f)e / (n - 1) : 0, px = x - vx * u, py = y - vy * u, r2 = rr * (1 - .55f * u); int R1 = (int)std::ceil(r2) + 1; for (int yy = (int)py - R1; yy <= (int)py + R1; yy++) for (int xx = (int)px - R1; xx <= (int)px + R1; xx++) if (xx >= 0 && yy >= 0 && xx < W && yy < H) { f m = jepit(r2 + .5f - std::hypot(xx + .5f - px, yy + .5f - py)); f& w = sp[(size_t)yy * W + xx]; w = max(w, m * am * (panas ? q.panas : .35f + .65f * Cair::R_(i * 3 + 5))); } } continue; }
        int x0 = max(0, (int)(x - R)), x1 = min(W - 1, (int)(x + R) + 1), y0 = max(0, (int)(y - R)), y1 = min(H - 1, (int)(y + R) + 1); f mb = panas ? q.panas : q.buih; for (int yy = y0; yy <= y1; yy++) for (int xx = x0; xx <= x1; xx++) { f dx = xx + .5f - x, dy = yy + .5f - y, d2 = dx * dx + dy * dy; if (d2 < R * R) { f h = std::sqrt(R * R - d2) / k; size_t e = (size_t)yy * W + xx; f zf = dz - h; if (zf < z[e]) z[e] = zf; t[e] += h * 2; f b2 = std::exp(-max(0.f, q.p.z * -4.f)); fo[e] += h * mb; ga[e] += h * q.garis * b2; } } } }
    Z.assign(N, 1e9f); for (auto* v : {&T, &F, &S, &G}) v->assign(N, 0.f);
#pragma omp parallel for schedule(static)
    for (size_t e = 0; e < N; e++) for (int q = 0; q < nt; q++) { Z[e] = min(Z[e], zz[q][e]); T[e] += tt[q][e]; F[e] += ff[q][e]; S[e] = max(S[e], ss[q][e]); G[e] += gg[q][e]; }
    int K = max(2, (int)std::lround(c.DX * rad * skl * 1.5f)); vector<f> g((2 * K + 1) * (2 * K + 1)); for (int y = -K; y <= K; y++) for (int x = -K; x <= K; x++) g[(y + K) * (2 * K + 1) + x + K] = std::exp(-(x * x + y * y) / (2.f * (K * .5f) * (K * .5f))); f pita = c.DX * 4.5f;
    for (int it = 0; it < 3; it++) { Z2 = Z;
#pragma omp parallel for schedule(dynamic, 8)
      for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { size_t e = (size_t)y * W + x; f z0 = Z2[e]; if (z0 > 1e8f) continue; f s = 0, m = 0; for (int dy = -K; dy <= K; dy++) { int yy = y + dy; if (yy < 0 || yy >= H) continue; for (int dx = -K; dx <= K; dx++) { int xx = x + dx; if (xx < 0 || xx >= W) continue; f zz_ = Z2[(size_t)yy * W + xx]; if (zz_ > z0 + pita) continue; f q = max(zz_, z0 - pita * .6f), wt = g[(dy + K) * (2 * K + 1) + dx + K]; s += q * wt; m += wt; } } Z[e] = s / m; } }
    f px = lebar / W; auto B8 = [](f v) { return (uint8_t)(jepit(v) * 255 + .5f); }; const size_t lb = (size_t)2 * W;
#pragma omp parallel for schedule(static)
    for (int y = 0; y < H; y++) for (int x = 0; x < W; x++) { size_t e = (size_t)y * W + x; f nx = 0, ny = 0; if (Z[e] < 1e8f) { auto beda = [&](size_t p, size_t n, bool ap, bool an) { f a_ = ap && Z[p] < 1e8f ? Z[e] - Z[p] : 1e9f, b_ = an && Z[n] < 1e8f ? Z[n] - Z[e] : 1e9f; if (std::fabs(a_) > 1e8f && std::fabs(b_) > 1e8f) return 0.f; return std::fabs(a_) < std::fabs(b_) ? a_ : b_; }; f gx = beda(e - 1, e + 1, x > 0, x < W - 1) / px, gy = beda(e - W, e + W, y > 0, y < H - 1) / px, l = 1 / std::sqrt(gx * gx + gy * gy + 1); nx = gx * l; ny = -gy * l; }
      f tb = T[e] / padatBagi, iv = T[e] > 1e-6f ? 1 / T[e] * 2 : 0; o[(size_t)y * lb + x] = B8(nx * .5f + .5f); o[(size_t)y * lb + W + x] = B8(ny * .5f + .5f); o[((size_t)y + H) * lb + x] = B8(1 - std::exp(-tb * kTebal)); o[((size_t)y + H) * lb + W + x] = panas ? B8(max(F[e] * iv, S[e])) : B8(max(max(F[e] * iv, .74f * jepit(G[e] * iv)), S[e])); }
  }
};
