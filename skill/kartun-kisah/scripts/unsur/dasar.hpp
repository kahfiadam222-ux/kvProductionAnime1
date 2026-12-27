// Dasar bersama: vektor, noise, bantuan kecil.
#pragma once
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <functional>
#include <string>
#include <vector>
#include <omp.h>
using std::vector; using std::max; using std::min; typedef float f;
struct V3 { f x = 0, y = 0, z = 0; };
inline V3 operator+(V3 a, V3 b) { return {a.x + b.x, a.y + b.y, a.z + b.z}; } inline V3 operator-(V3 a, V3 b) { return {a.x - b.x, a.y - b.y, a.z - b.z}; } inline V3 operator*(V3 a, f s) { return {a.x * s, a.y * s, a.z * s}; }
inline f dot(V3 a, V3 b) { return a.x * b.x + a.y * b.y + a.z * b.z; } inline f len(V3 a) { return std::sqrt(dot(a, a)); } inline V3 nrm(V3 a) { f l = len(a); return l > 1e-9f ? a * (1 / l) : V3{0, 1, 0}; } inline V3 cross(V3 a, V3 b) { return {a.y * b.z - a.z * b.y, a.z * b.x - a.x * b.z, a.x * b.y - a.y * b.x}; }
inline f jepit(f x, f a = 0, f b = 1) { return x < a ? a : x > b ? b : x; } inline f halus(f a, f b, f x) { f t = jepit((x - a) / (b - a)); return t * t * (3 - 2 * t); } inline f mix(f a, f b, f t) { return a + (b - a) * t; }
// noise nilai 3D halus
inline f hs(int x, int y, int z) { uint32_t h = (uint32_t)x * 374761393u + (uint32_t)y * 668265263u + (uint32_t)z * 1274126177u; h = (h ^ (h >> 13)) * 1103515245u; return ((h ^ (h >> 16)) & 0xffffff) / 16777216.f; }
inline f ns(f x, f y, f z) { int X = (int)std::floor(x), Y = (int)std::floor(y), Z = (int)std::floor(z); f a = x - X, b = y - Y, c = z - Z; a = a * a * a * (a * (a * 6 - 15) + 10); b = b * b * b * (b * (b * 6 - 15) + 10); c = c * c * c * (c * (c * 6 - 15) + 10); auto L = [](f p, f q, f t) { return p + (q - p) * t; }; return L(L(L(hs(X, Y, Z), hs(X + 1, Y, Z), a), L(hs(X, Y + 1, Z), hs(X + 1, Y + 1, Z), a), b), L(L(hs(X, Y, Z + 1), hs(X + 1, Y, Z + 1), a), L(hs(X, Y + 1, Z + 1), hs(X + 1, Y + 1, Z + 1), a), b), c); }
inline f fbm(f x, f y, f z, int o = 4) { f s = 0, a = .5f; for (int i = 0; i < o; i++) { s += a * ns(x, y, z); x = x * 2.03f + 17; y = y * 2.03f + 5; z = z * 2.03f + 11; a *= .5f; } return s; }

