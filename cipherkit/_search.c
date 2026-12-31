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
