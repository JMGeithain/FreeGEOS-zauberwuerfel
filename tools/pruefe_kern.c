/* Prueft zkern.goh und zgeo.goh auf dem PC, ohne GEOS:
 *     gcc -O2 -o pruefe tools/pruefe_kern.c && ./pruefe
 * Verglichen wird mit einem zweiten, anders gebauten Wuerfel aus
 * Drehmatrizen. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef uint8_t byte; typedef uint16_t word; typedef int16_t sword;
typedef uint32_t dword; typedef int32_t sdword; typedef int Boolean;
typedef struct { sword P_x, P_y; } Point;
#define TRUE 1
#define FALSE 0
#define MIN_N 2
#define MAX_N 12
#define MAX_HIST 3000
#define YAW0 (-35)
#define PITCH0 28
#include "../Zauberwuerfel/zkern.goh"
#include "../Zauberwuerfel/zgeo.goh"

#define CHECK(c, ...) do { if (!(c)) { printf("FEHLER: " __VA_ARGS__); puts(""); exit(1); } } while (0)

/* Vergleichswuerfel: Liste von Aufklebern mit Ort und Normale */
typedef struct { int p[3], n[3], col; } St;
static St st[6 * 144];
static int cnt;
static void ref_reset(void) {
    cnt = 0;
    for (int f = 0; f < 6; f++) for (int i = 0; i < sN; i++) for (int j = 0; j < sN; j++) {
        St *s = &st[cnt++]; int a = f / 2; memset(s, 0, sizeof *s);
        s->p[a] = f & 1 ? sN - 1 : 1 - sN; s->n[a] = f & 1 ? 1 : -1;
        s->p[(a + 1) % 3] = 2 * i - sN + 1; s->p[(a + 2) % 3] = 2 * j - sN + 1; s->col = f;
    }
}
static void rot(int *v, int k) { int u = (k + 1) % 3, w = (k + 2) % 3, t = v[u]; v[u] = -v[w]; v[w] = t; }
static void ref_turn(word m) {
    int k = MV_AXIS(m);
    for (int s = 0; s < cnt; s++) {
        int l = (st[s].p[k] + sN - 1) / 2;
        if (l < MV_LO(m) || l > MV_HI(m)) continue;
        for (int q = 0; q < MV_Q(m); q++) { rot(st[s].p, k); rot(st[s].n, k); }
    }
}
static int same(void) {
    for (int s = 0; s < cnt; s++) {
        int a = 0; while (!st[s].n[a]) a++;
        int f = 2 * a + (st[s].n[a] > 0), i = (st[s].p[(a + 1) % 3] + sN - 1) / 2, j = (st[s].p[(a + 2) % 3] + sN - 1) / 2;
        if (cube[(f * sN + i) * sN + j] != st[s].col) return 0;
    }
    return 1;
}
int main(void) {
    int picks = 0;
    for (sN = 2; sN <= 12; sN++) {
        CubeReset(); ref_reset(); CHECK(CubeSolved(), "Start");
        for (int z = 0; z < 4000; z++) {
            word lo = rand() % sN, hi = lo + rand() % (sN - lo), m = MOVE(rand() % 3, lo, hi, 1 + rand() % 3);
            CubeTurn(m); ref_turn(m); CHECK(same(), "Zug %x bei N=%d", m, sN);
        }
        /* mischen und zuruecknehmen */
        CubeReset(); word n = ScrambleLen();
        while (n--) ScrambleStep();
        CHECK(!CubeSolved(), "nicht gemischt");
        while (sHistN) CubeTurn(MoveInverse(sHist[--sHistN]));
        CHECK(CubeSolved(), "Ruecknahme N=%d", sN);
        /* Verlauf laeuft ueber */
        CubeReset(); for (int z = 0; z < 7001; z++) ScrambleStep();
        CHECK(sHistLost && sHistN <= MAX_HIST, "Ueberlauf");
        /* Mitte jedes sichtbaren Aufklebers muss getroffen werden, und
         * alles bleibt im Bild */
        for (int side = 128; side <= 640; side += 256)
        for (sYaw = -350; sYaw < 360; sYaw += 23) for (sPitch = -90; sPitch <= 90; sPitch += 15) {
            SetupView(side, 0);
            for (int f = 0; f < 6; f++) {
                Point q[4]; FaceQuad(f, -ONE, -ONE, ONE, ONE, q);
                for (int e = 0; e < 4; e++) CHECK(q[e].P_x >= 0 && q[e].P_x < side && q[e].P_y >= 0 && q[e].P_y < side, "aus dem Bild");
                sdword ar = abs((q[1].P_x-q[0].P_x)*(q[2].P_y-q[0].P_y)-(q[2].P_x-q[0].P_x)*(q[1].P_y-q[0].P_y));
                if (!FaceVisible(q, f & 1) || ar < side * side / 14) continue;
                for (int i = 0; i < sN; i++) for (int j = 0; j < sN; j++) {
                    Point p; word g, a, b; FacePoint(f, EdgePos(i) + ONE / sN, EdgePos(j) + ONE / sN, &p);
                    int ok = PickSticker(p.P_x, p.P_y, &g, &a, &b);
                    if (side == 128) continue;    /* kleines Bild: wird nicht gefasst */
                    CHECK(ok && g == f && a == i && b == j, "Treffer N=%d f=%d %d,%d -> %d %d,%d (yaw %d pitch %d)", sN, f, i, j, g, a, b, sYaw, sPitch);
                    picks++;
                }
            }
        }
    }
    /* Tastennamen: vorn zeigt am meisten zu uns, rechts nach rechts */
    for (sYaw = -359; sYaw < 360; sYaw++) {
        if ((sYaw + 720) % 90 == 45) continue;
        sPitch = 0; SetupView(400, 0);
        for (int nm = 2; nm < 6; nm++) {
            int f = FaceByName(nm), s = f & 1 ? 1 : -1, *z = 0; (void) z;
            int val = s * vm[f / 2][nm < 4 ? 0 : 2]; if (nm == 2 || nm == 5) val = -val;
            CHECK(val > 11500, "Name %d bei yaw %d", nm, sYaw);
        }
    }
    printf("in Ordnung: 2x2x2 bis 12x12x12, %d Treffer geprueft\n", picks);
    return 0;
}
