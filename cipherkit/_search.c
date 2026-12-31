/* Searches used by cipherkit/homophonic.py and cipherkit/shifted.py; cipherkit/_native.py compiles
 * this file on first use.
 *
 * Score (both): mean over 5-letter windows of log(1 + corpus count), divided by the index of
 * coincidence of the decoded text. Windows never cross a run boundary. Only the windows that
 * hold a changed symbol are rescored, so a move costs a few dozen lookups.
 *
 * homophonic_solve: simulated annealing in sweeps. Each sweep offers every free symbol every value, then
 * offers every pair of symbols a swap. Each restart begins from a random key.
 *
 * shifted_solve: every combination of starting letters for rows that each run through the alphabet.
 */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static uint64_t next_u64(uint64_t *s) { /* splitmix64 */
    uint64_t z = (*s += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
}
static double unit(uint64_t *s) { return (next_u64(s) >> 11) * (1.0 / 9007199254740992.0); }
static int below(uint64_t *s, int n) { return (int)(next_u64(s) % (uint64_t)n); }

typedef struct {
    int n_sym, n_val, n_win;
    const int *win;              /* n_win * 5 symbol ids */
    const float *table;          /* n_val^5 */
    const int *count;            /* tokens per symbol */
    int *start, *list;           /* windows holding each symbol */
    int *key;
    float *w;                    /* current value of each window */
    double sum;
    long *vc;                    /* tokens per value */
    double sq;                   /* sum of squares of vc */
    double total;
    int *mark, stamp;
    int *touched; float *old; int n_touched;
} State;

static float window(const State *s, int i) {
    const int *q = s->win + 5 * i, *k = s->key;
    int v = s->n_val;
    return s->table[(((k[q[0]] * v + k[q[1]]) * v + k[q[2]]) * v + k[q[3]]) * v + k[q[4]]];
}
static double value(const State *s) {
    double ic = s->sq / (s->total * s->total) * s->n_val;
    return 100.0 * s->sum / s->n_win / ic;
}
static void recount(State *s, int sym, int to) {
    int from = s->key[sym];
    double c = s->count[sym];
    s->sq += 2 * c * (s->vc[to] - s->vc[from]) + 2 * c * c;
    s->vc[from] -= s->count[sym];
    s->vc[to] += s->count[sym];
    s->key[sym] = to;
}
static void rescore(State *s, int sym) {
    for (int j = s->start[sym]; j < s->start[sym + 1]; j++) {
        int i = s->list[j];
        if (s->mark[i] == s->stamp) continue;
        s->mark[i] = s->stamp;
        s->touched[s->n_touched] = i;
        s->old[s->n_touched++] = s->w[i];
        float x = window(s, i);
        s->sum += x - s->w[i];
        s->w[i] = x;
    }
}
static void restore(State *s) {
    for (int j = 0; j < s->n_touched; j++) {
        int i = s->touched[j];
        s->sum += s->old[j] - s->w[i];
        s->w[i] = s->old[j];
    }
}
static void refresh(State *s) {
    s->sum = 0;
    for (int i = 0; i < s->n_win; i++) s->sum += (s->w[i] = window(s, i));
}

/* fixed[sym] is a value or -1. best_keys (restarts * n_sym) and best_scores (restarts) are filled. */
int homophonic_solve(int n_sym, int n_val, int n_win, const int *win, const float *table,
                     const int *count, const int *fixed, int restarts, int sweeps,
                     double t0, double t1, uint64_t seed, int *best_keys, double *best_scores) {
    State s = {0};
    s.n_sym = n_sym; s.n_val = n_val; s.n_win = n_win; s.win = win; s.table = table; s.count = count;
    s.start = calloc(n_sym + 1, sizeof(int)); s.list = malloc(sizeof(int) * (5 * n_win + 1));
    s.key = malloc(sizeof(int) * n_sym); s.w = malloc(sizeof(float) * n_win);
    s.vc = malloc(sizeof(long) * n_val); s.mark = calloc(n_win, sizeof(int));
    s.touched = malloc(sizeof(int) * n_win); s.old = malloc(sizeof(float) * n_win);
    int *freesym = malloc(sizeof(int) * n_sym), n_free = 0, rc = 0;
    if (!s.start || !s.list || !s.key || !s.w || !s.vc || !s.mark || !s.touched || !s.old || !freesym) {
        rc = 1; goto done;
    }
    int at = 0;
    for (int a = 0; a < n_sym; a++) {
        s.start[a] = at;
        for (int i = 0; i < n_win; i++)
            for (int j = 0; j < 5; j++)
                if (win[5 * i + j] == a) { s.list[at++] = i; break; }
        s.total += count[a];
        if (fixed[a] < 0) freesym[n_free++] = a;
    }
    s.start[n_sym] = at;

    for (int r = 0; r < restarts; r++) {
        uint64_t rng = seed + (uint64_t)r * 0x9E3779B9ULL + 1;
        for (int v = 0; v < n_val; v++) s.vc[v] = 0;
        for (int a = 0; a < n_sym; a++) {
            s.key[a] = fixed[a] >= 0 ? fixed[a] : below(&rng, n_val);
            s.vc[s.key[a]] += count[a];
        }
        s.sq = 0;
        for (int v = 0; v < n_val; v++) s.sq += (double)s.vc[v] * s.vc[v];
        refresh(&s);
        double cur = value(&s), best = cur;
        int *bk = best_keys + (size_t)r * n_sym;
        memcpy(bk, s.key, sizeof(int) * n_sym);
        for (int sweep = 0; sweep < sweeps && n_free; sweep++) {
            double t = t0 * pow(t1 / t0, sweeps > 1 ? (double)sweep / (sweeps - 1) : 1.0);
            int so = below(&rng, n_free);
            refresh(&s); /* clears float drift */
            for (int x = 0; x < n_free; x++) {
                int a = freesym[(x + so) % n_free], vo = below(&rng, n_val);
                for (int y = 0; y < n_val; y++) {
                    int to = (y + vo) % n_val, from = s.key[a];
                    if (to == from) continue;
                    s.stamp++; s.n_touched = 0;
                    recount(&s, a, to); rescore(&s, a);
                    double now = value(&s);
                    if (now >= cur || unit(&rng) < exp((now - cur) / t)) {
                        cur = now;
                        if (cur > best) { best = cur; memcpy(bk, s.key, sizeof(int) * n_sym); }
                    } else { recount(&s, a, from); restore(&s); }
                }
            }
            for (int x = 0; x < n_free; x++)
                for (int y = x + 1; y < n_free; y++) {
                    int a = freesym[(x + so) % n_free], b = freesym[(y + so) % n_free];
                    int va = s.key[a], vb = s.key[b];
                    if (va == vb) continue;
                    s.stamp++; s.n_touched = 0;
                    recount(&s, a, vb); recount(&s, b, va);
                    rescore(&s, a); rescore(&s, b);
                    double now = value(&s);
                    if (now >= cur || unit(&rng) < exp((now - cur) / t)) {
                        cur = now;
                        if (cur > best) { best = cur; memcpy(bk, s.key, sizeof(int) * n_sym); }
                    } else { recount(&s, a, va); recount(&s, b, vb); restore(&s); }
                }
        }
        best_scores[r] = best;
    }
done:
    free(s.start); free(s.list); free(s.key); free(s.w); free(s.vc); free(s.mark);
    free(s.touched); free(s.old); free(freesym);
    return rc;
}

/* Sign i stands in row[i] at place[i]; its letter is (start of the row + place) mod n_val.
 * Tries all n_val^n_row starts. best_starts (top * n_row) and best_scores (top) are filled, best first. */
int shifted_solve(int n_sym, int n_row, int n_val, int n_win, const int *win, const float *table,
                  const int *count, const int *row, const int *place, int top,
                  int *best_starts, double *best_scores) {
    int *key = malloc(sizeof(int) * n_sym), *st = calloc(n_row, sizeof(int));
    long *vc = malloc(sizeof(long) * n_val);
    if (!key || !st || !vc) { free(key); free(st); free(vc); return 1; }
    double total = 0;
    for (int a = 0; a < n_sym; a++) total += count[a];
    for (int i = 0; i < top; i++) best_scores[i] = -1;
    for (;;) {
        memset(vc, 0, sizeof(long) * n_val);
        for (int a = 0; a < n_sym; a++) {
            key[a] = (st[row[a]] + place[a]) % n_val;
            vc[key[a]] += count[a];
        }
        double sum = 0, sq = 0;
        for (int i = 0; i < n_win; i++) {
            const int *q = win + 5 * i;
            sum += table[(((key[q[0]] * n_val + key[q[1]]) * n_val + key[q[2]]) * n_val + key[q[3]]) * n_val + key[q[4]]];
        }
        for (int v = 0; v < n_val; v++) sq += (double)vc[v] * vc[v];
        double now = 100.0 * sum / n_win / (sq / (total * total) * n_val);
        if (now > best_scores[top - 1]) {
            int at = top - 1;
            for (; at > 0 && best_scores[at - 1] < now; at--) {
                best_scores[at] = best_scores[at - 1];
                memcpy(best_starts + at * n_row, best_starts + (at - 1) * n_row, sizeof(int) * n_row);
            }
            best_scores[at] = now;
            memcpy(best_starts + at * n_row, st, sizeof(int) * n_row);
        }
        int r = n_row - 1;
        while (r >= 0 && ++st[r] == n_val) st[r--] = 0;
        if (r < 0) break;
    }
    free(key); free(st); free(vc);
    return 0;
}

/* Search for a cipher whose signs stand for units: letters, syllables, short words. After Lasry,
 * Waldispuhl and Megyesi, "Deciphering Historical Syllabic Ciphers" (HistoCrypt 2024). Windows are 4 signs,
 * the score is the one at the top of this file taken over units, and `table` holds log(1 + corpus
 * count) in 1/20ths, one byte per unit 4-gram, so 150 units fit in 500 MB.
 *
 * Every move swaps the values of two signs, which keeps the number of signs per unit as `start_key`
 * has it. In the last `reassign` sweeps a sign may also take any value, which corrects that number.
 * Doing so from the start fails: the score's divisor then pulls signs to rare units. */
static float unit_window(const int *q, const int *k, const uint8_t *t, size_t v) {
    return t[((k[q[0]] * v + k[q[1]]) * v + k[q[2]]) * v + k[q[3]]];
}
int syllabic_solve(int n_sym, int n_val, int n_win, const int *win, const uint8_t *table,
                   const int *count, const int *fixed, const int *start_key, int reassign, int sweeps,
                   double t0, double t1, uint64_t seed, int *best_key, double *best_score) {
    int rc = 1, n_free = 0, at = 0, stamp = 0;
    int *start = calloc(n_sym + 1, sizeof(int)), *list = malloc(sizeof(int) * (4 * n_win + 1));
    int *key = malloc(sizeof(int) * n_sym), *freesym = malloc(sizeof(int) * n_sym);
    int *mark = calloc(n_win + 1, sizeof(int)), *touched = malloc(sizeof(int) * (n_win + 1));
    float *w = malloc(sizeof(float) * (n_win + 1)), *new_w = malloc(sizeof(float) * (n_win + 1));
    long *vc = calloc(n_val, sizeof(long));
    if (!start || !list || !key || !freesym || !mark || !touched || !w || !new_w || !vc) goto done;
    rc = 0;
    double total = 0, sq = 0, sum = 0;
    uint64_t rng = seed + 1;
    for (int a = 0; a < n_sym; a++) {
        start[a] = at;
        for (int i = 0; i < n_win; i++)
            for (int j = 0; j < 4; j++)
                if (win[4 * i + j] == a) { list[at++] = i; break; }
        total += count[a];
        key[a] = fixed[a] >= 0 ? fixed[a] : start_key[a];
        if (fixed[a] < 0) freesym[n_free++] = a;
    }
    start[n_sym] = at;
    for (int x = n_free - 1; x > 0; x--) { /* shuffle the values among the free signs */
        int y = below(&rng, x + 1), a = freesym[x], b = freesym[y], t = key[a];
        key[a] = key[b]; key[b] = t;
    }
    for (int a = 0; a < n_sym; a++) vc[key[a]] += count[a];
    for (int v = 0; v < n_val; v++) sq += (double)vc[v] * vc[v];
    for (int i = 0; i < n_win; i++) sum += (w[i] = unit_window(win + 4 * i, key, table, n_val));
    double scale = 5.0 * total * total / ((double)n_win * n_val), cur = scale * sum / sq, best = cur;
    memcpy(best_key, key, sizeof(int) * n_sym);
    for (int sweep = 0; sweep < sweeps && n_free; sweep++) {
        double t = t0 * pow(t1 / t0, sweeps > 1 ? (double)sweep / (sweeps - 1) : 1.0);
        int so = below(&rng, n_free);
        for (int x = 0; x < n_free; x++)
            for (int y = x + 1; y < n_free + (sweep >= sweeps - reassign ? n_val : 0); y++) {
                int a = freesym[(x + so) % n_free], b = -1, va = key[a], to;
                if (y < n_free) { b = freesym[(y + so) % n_free]; to = key[b]; }
                else to = y - n_free;
                if (to == va) continue;
                double ca = count[a], cb = b >= 0 ? count[b] : 0, d = ca - cb;
                double sq2 = sq + 2 * d * (vc[to] - vc[va]) + 2 * d * d, sum2 = sum;
                int n = 0;
                key[a] = to; if (b >= 0) key[b] = va;
                stamp++;
                for (int half = 0; half < (b >= 0 ? 2 : 1); half++) {
                    int s = half ? b : a;
                    for (int j = start[s]; j < start[s + 1]; j++) {
                        int i = list[j];
                        if (mark[i] == stamp) continue;
                        mark[i] = stamp;
                        float z = unit_window(win + 4 * i, key, table, n_val);
                        sum2 += z - w[i]; touched[n] = i; new_w[n++] = z;
                    }
                }
                double now = scale * sum2 / sq2;
                if (now >= cur || unit(&rng) < exp((now - cur) / t)) {
                    vc[va] -= (long)d; vc[to] += (long)d;
                    for (int j = 0; j < n; j++) w[touched[j]] = new_w[j];
                    sum = sum2; sq = sq2; cur = now;
                    if (cur > best) { best = cur; memcpy(best_key, key, sizeof(int) * n_sym); }
                } else { key[a] = va; if (b >= 0) key[b] = to; }
            }
    }
    *best_score = best;
done:
    free(start); free(list); free(key); free(freesym); free(mark); free(touched); free(w); free(new_w); free(vc);
    return rc;
}

static int cmp_u32(const void *a, const void *b) {
    uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b;
    return (x > y) - (x < y);
}
/* Fill `table` (n_val^4 zeroed bytes) from unit ids; a negative id is a break. n_val <= 255. */
int unit_table(int n_val, long n, const int *ids, double weight, uint8_t *table) {
    uint32_t *g = malloc(sizeof(uint32_t) * (n + 1)), v = n_val;
    long m = 0;
    if (!g) return 1;
    for (long i = 0; i + 3 < n; i++)
        if (ids[i] >= 0 && ids[i + 1] >= 0 && ids[i + 2] >= 0 && ids[i + 3] >= 0)
            g[m++] = ((ids[i] * v + ids[i + 1]) * v + ids[i + 2]) * v + ids[i + 3];
    qsort(g, m, sizeof(uint32_t), cmp_u32);
    for (long i = 0, j; i < m; i = j) {
        for (j = i; j < m && g[j] == g[i]; j++) {}
        double x = 20.0 * log1p((j - i) * weight) + 0.5;
        table[g[i]] = x > 255 ? 255 : (uint8_t)x;
    }
    free(g);
    return 0;
}
