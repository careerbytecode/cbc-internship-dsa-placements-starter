"""Practice judge of the Coding & DSA for Placements internship (CareerByteCode). Plain Python 3, nothing to install, offline.
Every set (1-20) is a practice placement drive with its own hidden test cases. You write a function, then check(fn, name, MY_SET)
runs it on 25 hidden cases (like an online judge) and tells you how many passed. 4 problems a day, 60 in 15 days.
The reference answers are inside this file so the judge works offline; solve first, read them only after."""
import bisect, copy, heapq, random
from collections import Counter, deque

DRIVES = ["Nova Tech", "Bluepeak Systems", "Orbit Labs", "Kaveri Software", "Lotus Digital", "Pinecone Data", "Riverstone IT",
          "Sunrise Infotech", "Coral Cloud", "Indigo Apps", "Maple Analytics", "Zenith Soft", "Banyan Networks", "Falcon Code",
          "Quartz Solutions", "Marigold Tech", "Summit Logic", "Neem Systems", "Harbor Labs", "Aster Works"]
CITIES = ["Chennai", "Madurai", "Bengaluru", "Coimbatore", "Pune", "Hyderabad", "Kochi", "Mumbai", "Delhi", "Jaipur",
          "Lucknow", "Kolkata", "Ahmedabad", "Mysuru", "Trichy", "Chandigarh", "Indore", "Goa", "Vizag", "Puducherry"]


def shop(s):
    s = max(1, min(20, int(s)))
    return {"set": s, "biz": DRIVES[s - 1], "city": CITIES[s - 1], "kind": "practice placement coding round"}


def _ints(r, n, lo=-50, hi=50):
    return [r.randint(lo, hi) for _ in range(n)]


def _grid(r):
    n, m = r.randint(2, 6), r.randint(2, 6)
    g = [[1 if r.random() < 0.3 else 0 for _ in range(m)] for _ in range(n)]
    return g


# ---------- reference answers (read only after you solve) ----------
def _second_largest(a):
    u = sorted(set(a)); return u[-2] if len(u) > 1 else None
def _two_sum(a, t):
    seen = {}
    for j, x in enumerate(a):
        if t - x in seen: return [seen[t - x], j]
        seen[x] = j
    return []
def _kadane(a):
    best = cur = a[0]
    for x in a[1:]: cur = max(x, cur + x); best = max(best, cur)
    return best
def _rotate(a, k):
    if not a: return a
    k %= len(a); return a[-k:] + a[:-k] if k else a[:]
def _first_unique(s):
    c = Counter(s)
    for i, ch in enumerate(s):
        if c[ch] == 1: return i
    return -1
def _longest_consecutive(a):
    s = set(a); best = 0
    for x in s:
        if x - 1 not in s:
            y = x
            while y + 1 in s: y += 1
            best = max(best, y - x + 1)
    return best
def _pair_sum_sorted(a, t):
    i, j = 0, len(a) - 1
    while i < j:
        if a[i] + a[j] == t: return True
        if a[i] + a[j] < t: i += 1
        else: j -= 1
    return False
def _longest_unique(s):
    last, start, best = {}, 0, 0
    for i, ch in enumerate(s):
        if ch in last and last[ch] >= start: start = last[ch] + 1
        last[ch] = i; best = max(best, i - start + 1)
    return best
def _inversions(a):
    return sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] > a[j])
def _first_occ(a, x):
    i = bisect.bisect_left(a, x); return i if i < len(a) and a[i] == x else -1
def _isqrt(n):
    x = int(n ** 0.5)
    while x * x > n: x -= 1
    while (x + 1) * (x + 1) <= n: x += 1
    return x
def _valid(s):
    st, pair = [], {")": "(", "]": "[", "}": "{"}
    for ch in s:
        if ch in "([{": st.append(ch)
        elif not st or st.pop() != pair[ch]: return False
    return not st
def _next_greater(a):
    out = []
    for i, x in enumerate(a):
        out.append(next((y for y in a[i + 1:] if y > x), -1))
    return out
def _rpn(tokens):
    st = []
    for t in tokens:
        if t in "+-*":
            b, a = st.pop(), st.pop(); st.append(a + b if t == "+" else a - b if t == "-" else a * b)
        else: st.append(int(t))
    return st[0]
def _span(p):
    return [next((i - j for j in range(i - 1, -1, -1) if p[j] > p[i]), i + 1) for i in range(len(p))]
def _subset_sums(a):
    out = [0]
    for x in a: out += [y + x for y in out]
    return sorted(out)
def _perm_count(s):
    from math import factorial
    n = factorial(len(s))
    for v in Counter(s).values(): n //= factorial(v)
    return n
def _middle(a):
    return a[len(a) // 2]
def _has_cycle(vals, pos):
    return pos >= 0
def _bst(vals):
    return sorted(vals)
def _bst_height(vals):
    root = None; h = 0
    nodes = {}
    for v in vals:
        if root is None:
            root = [v, None, None]; h = 1; continue
        n, d = root, 1
        while True:
            d += 1; side = 1 if v < n[0] else 2
            if n[side] is None: n[side] = [v, None, None]; break
            n = n[side]
        h = max(h, d)
    return h
def _level_order(vals):
    if not vals: return []
    root = [vals[0], None, None]
    for v in vals[1:]:
        n = root
        while True:
            side = 1 if v < n[0] else 2
            if n[side] is None: n[side] = [v, None, None]; break
            n = n[side]
    out, q = [], [root]
    while q:
        out.append([n[0] for n in q]); q = [c for n in q for c in (n[1], n[2]) if c]
    return out
def _lca(vals, a, b):
    root = [vals[0], None, None]
    for v in vals[1:]:
        n = root
        while True:
            side = 1 if v < n[0] else 2
            if n[side] is None: n[side] = [v, None, None]; break
            n = n[side]
    n = root
    while True:
        if a < n[0] and b < n[0]: n = n[1]
        elif a > n[0] and b > n[0]: n = n[2]
        else: return n[0]
def _grid_path(g):
    n, m = len(g), len(g[0])
    if g[0][0] or g[n - 1][m - 1]: return -1
    dist = {(0, 0): 0}; q = deque([(0, 0)])
    while q:
        x, y = q.popleft()
        if (x, y) == (n - 1, m - 1): return dist[(x, y)]
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if 0 <= a < n and 0 <= b < m and not g[a][b] and (a, b) not in dist:
                dist[(a, b)] = dist[(x, y)] + 1; q.append((a, b))
    return -1
def _islands(g):
    g = [row[:] for row in g]; n, m = len(g), len(g[0]); c = 0
    for i in range(n):
        for j in range(m):
            if g[i][j] == 1:
                c += 1; st = [(i, j)]; g[i][j] = 0
                while st:
                    x, y = st.pop()
                    for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if 0 <= a < n and 0 <= b < m and g[a][b] == 1: g[a][b] = 0; st.append((a, b))
    return c
def _components(n, edges):
    p = list(range(n))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges: p[f(a)] = f(b)
    return len({f(x) for x in range(n)})
def _can_finish(n, pre):
    indeg = [0] * n; g = [[] for _ in range(n)]
    for a, b in pre: g[b].append(a); indeg[a] += 1
    q = [i for i in range(n) if indeg[i] == 0]; seen = 0
    while q:
        x = q.pop(); seen += 1
        for y in g[x]:
            indeg[y] -= 1
            if indeg[y] == 0: q.append(y)
    return seen == n
def _stairs(n):
    a, b = 1, 1
    for _ in range(n): a, b = b, a + b
    return a
def _coins(coins, amt):
    INF = 10 ** 9; d = [0] + [INF] * amt
    for x in range(1, amt + 1):
        for c in coins:
            if c <= x: d[x] = min(d[x], d[x - c] + 1)
    return d[amt] if d[amt] < INF else -1
def _lis(a):
    t = []
    for x in a:
        i = bisect.bisect_left(t, x)
        if i == len(t): t.append(x)
        else: t[i] = x
    return len(t)
def _lcs(a, b):
    d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a)):
        for j in range(len(b)):
            d[i + 1][j + 1] = d[i][j] + 1 if a[i] == b[j] else max(d[i][j + 1], d[i + 1][j])
    return d[-1][-1]
def _merge_iv(iv):
    out = []
    for s, e in sorted(iv):
        if out and s <= out[-1][1]: out[-1][1] = max(out[-1][1], e)
        else: out.append([s, e])
    return out
def _meetings(iv):
    c, end = 0, -10 ** 9
    for s, e in sorted(iv, key=lambda x: (x[1], x[0])):
        if s >= end: c += 1; end = e
    return c
def _platforms(arr, dep):
    ev = sorted([(a, 1) for a in arr] + [(d, -1) for d in dep], key=lambda x: (x[0], -x[1]))
    cur = best = 0
    for _, k in ev: cur += k; best = max(best, cur)
    return best
def _product_except(a):
    out = []
    for i in range(len(a)):
        p = 1
        for j, x in enumerate(a):
            if j != i: p *= x
        out.append(p)
    return out
def _longest_pal(s):
    best = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            if s[i:j + 1] == s[i:j + 1][::-1]: best = max(best, j - i + 1)
    return best
def _paths(g):
    n, m = len(g), len(g[0]); d = [[0] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if g[i][j]: continue
            d[i][j] = 1 if i == j == 0 else (d[i - 1][j] if i else 0) + (d[i][j - 1] if j else 0)
    return d[-1][-1]
def _topk(a, k):
    c = Counter(a); return [x for x, _ in sorted(c.items(), key=lambda t: (-t[1], t[0]))[:k]]


def _word(r, n, abc="abcde"):
    return "".join(r.choice(abc) for _ in range(n))
def _distinct(r, n):
    return r.sample(range(-60, 60), n)
def _two_sum_case(r):
    a = _distinct(r, r.randint(4, 10)); i, j = sorted(r.sample(range(len(a)), 2))
    return (a, a[i] + a[j])
def _rot_sorted(r):
    a = sorted(_distinct(r, r.randint(1, 12))); k = r.randrange(len(a)); a = a[k:] + a[:k]
    return (a, r.choice(a + [99]))
def _search_rot(a, x):
    return a.index(x) if x in a else -1
def _brackets(r):
    return "".join(r.choice("()[]{}") for _ in range(r.randint(0, 10))) if r.random() < 0.5 else r.choice(["()", "([]{})", "{[()]}()", "(()", "([)]", "{{}}[]"])
def _rpn_case(r):
    toks = [str(r.randint(1, 9))]; depth = 1
    while len(toks) < 9 or depth > 1:
        if depth >= 2 and (r.random() < 0.5 or len(toks) >= 9): toks.append(r.choice("+-*")); depth -= 1
        else: toks.append(str(r.randint(1, 9))); depth += 1
    return (toks,)
def _cycle_case(r):
    v = _ints(r, r.randint(1, 8)); return (v, r.choice([-1, r.randrange(len(v))]))
def _lca_case(r):
    v = _distinct(r, r.randint(2, 10)); a, b = r.sample(v, 2); return (v, a, b)
def _graph_case(r):
    n = r.randint(1, 8); return (n, [list(r.sample(range(n), 2)) for _ in range(r.randint(0, n))] if n > 1 else [])
def _iv_case(r):
    out = []
    for _ in range(r.randint(1, 7)):
        s = r.randint(0, 20); out.append([s, s + r.randint(0, 6)])
    return (out,)
def _trains(r):
    n = r.randint(1, 7); arr = sorted(r.randint(900, 1200) for _ in range(n)); dep = [a + r.randint(5, 60) for a in arr]
    return (arr, dep)


PROBLEMS = {  # name: (day, make a case, reference answer)
    "max_of": (1, lambda r: (_ints(r, r.randint(1, 12)),), max),
    "second_largest": (1, lambda r: (_ints(r, r.randint(1, 10), 0, 9),), _second_largest),
    "reverse_list": (1, lambda r: (_ints(r, r.randint(0, 10)),), lambda a: a[::-1]),
    "count_evens": (1, lambda r: (_ints(r, r.randint(0, 12)),), lambda a: sum(x % 2 == 0 for x in a)),
    "two_sum": (2, _two_sum_case, _two_sum),
    "move_zeros": (2, lambda r: ([r.choice([0, 0, r.randint(1, 9)]) for _ in range(r.randint(0, 10))],), lambda a: [x for x in a if x] + [0] * a.count(0)),
    "max_subarray": (2, lambda r: (_ints(r, r.randint(1, 12), -20, 20),), _kadane),
    "rotate_right": (2, lambda r: (_ints(r, r.randint(0, 8)), r.randint(0, 20)), _rotate),
    "is_palindrome": (3, lambda r: (r.choice([_word(r, 5), "level", "abba", "racecar", "Nitin"]),), lambda s: s.lower() == s.lower()[::-1]),
    "is_anagram": (3, lambda r: (_word(r, 5), _word(r, 5, "abc")) if r.random() < 0.5 else (lambda w: (w, "".join(r.sample(w, len(w)))))(_word(r, 6)), lambda a, b: sorted(a) == sorted(b)),
    "first_unique": (3, lambda r: (_word(r, r.randint(1, 9), "abcd"),), _first_unique),
    "reverse_words": (3, lambda r: (" ".join(_word(r, r.randint(1, 4)) for _ in range(r.randint(1, 5))),), lambda s: " ".join(s.split()[::-1])),
    "most_frequent": (4, lambda r: (_ints(r, r.randint(1, 12), 0, 5),), lambda a: min(Counter(a).items(), key=lambda t: (-t[1], t[0]))[0]),
    "has_duplicate": (4, lambda r: (_ints(r, r.randint(0, 8), 0, 20),), lambda a: len(set(a)) < len(a)),
    "longest_consecutive": (4, lambda r: (_ints(r, r.randint(0, 12), 0, 15),), _longest_consecutive),
    "count_pairs_sum": (4, lambda r: (_ints(r, r.randint(0, 10), 0, 9), r.randint(0, 18)), lambda a, t: sum(1 for i in range(len(a)) for j in range(i + 1, len(a)) if a[i] + a[j] == t)),
    "pair_sum_sorted": (5, lambda r: (sorted(_ints(r, r.randint(0, 10), 0, 30)), r.randint(0, 60)), _pair_sum_sorted),
    "longest_unique": (5, lambda r: (_word(r, r.randint(0, 14), "abcdef"),), _longest_unique),
    "max_window_sum": (5, lambda r: (lambda a: (a, r.randint(1, len(a))))(_ints(r, r.randint(1, 12))), lambda a, k: max(sum(a[i:i + k]) for i in range(len(a) - k + 1))),
    "remove_dups_sorted": (5, lambda r: (sorted(_ints(r, r.randint(0, 12), 0, 6)),), lambda a: sorted(set(a))),
    "merge_sort": (6, lambda r: (_ints(r, r.randint(0, 14)),), sorted),
    "count_inversions": (6, lambda r: (_ints(r, r.randint(0, 12), 0, 20),), _inversions),
    "kth_smallest": (6, lambda r: (lambda a: (a, r.randint(1, len(a))))(_ints(r, r.randint(1, 12))), lambda a, k: sorted(a)[k - 1]),
    "sort_by_count": (6, lambda r: (_ints(r, r.randint(0, 12), 0, 6),), lambda a: sorted(a, key=lambda x: (-a.count(x), x))),
    "binary_search": (7, lambda r: (lambda a: (a, r.choice(a + [100])))(sorted(_distinct(r, r.randint(1, 15)))), lambda a, x: a.index(x) if x in a else -1),
    "first_position": (7, lambda r: (lambda a: (a, r.choice(a + [100])))(sorted(_ints(r, r.randint(1, 15), 0, 8))), _first_occ),
    "sqrt_floor": (7, lambda r: (r.choice([0, 1, r.randint(2, 10 ** 6)]),), _isqrt),
    "search_rotated": (7, _rot_sorted, _search_rot),
    "valid_brackets": (8, lambda r: (_brackets(r),), _valid),
    "next_greater": (8, lambda r: (_ints(r, r.randint(0, 10), 0, 20),), _next_greater),
    "eval_rpn": (8, _rpn_case, _rpn),
    "stock_span": (8, lambda r: (_ints(r, r.randint(0, 10), 10, 99),), _span),
    "factorial": (9, lambda r: (r.randint(0, 15),), lambda n: __import__("math").factorial(n)),
    "fib": (9, lambda r: (r.randint(0, 60),), lambda n: (lambda f: f(f, n))(lambda f, k, a=0, b=1: a if k == 0 else f(f, k - 1, b, a + b))),
    "subset_sums": (9, lambda r: (_ints(r, r.randint(0, 6), 1, 9),), _subset_sums),
    "count_arrangements": (9, lambda r: (_word(r, r.randint(1, 7), "aab c"),), _perm_count),
    "reverse_linked": (10, lambda r: (_ints(r, r.randint(0, 9)),), lambda a: a[::-1]),
    "middle_node": (10, lambda r: (_ints(r, r.randint(1, 9)),), _middle),
    "merge_linked": (10, lambda r: (sorted(_ints(r, r.randint(0, 6))), sorted(_ints(r, r.randint(0, 6)))), lambda a, b: sorted(a + b)),
    "has_cycle": (10, _cycle_case, _has_cycle),
    "bst_inorder": (11, lambda r: (_ints(r, r.randint(0, 10)),), _bst),
    "bst_height": (11, lambda r: (_distinct(r, r.randint(0, 10)),), _bst_height),
    "level_order": (11, lambda r: (_distinct(r, r.randint(0, 9)),), _level_order),
    "bst_lca": (11, _lca_case, _lca),
    "grid_shortest_path": (12, lambda r: (_grid(r),), _grid_path),
    "count_islands": (12, lambda r: ([[1 if r.random() < 0.45 else 0 for _ in range(r.randint(1, 6))] for _ in range(1)] if False else (lambda n, m: [[1 if r.random() < 0.45 else 0 for _ in range(m)] for _ in range(n)])(r.randint(1, 6), r.randint(1, 6)),), _islands),
    "count_components": (12, _graph_case, _components),
    "can_finish": (12, _graph_case, _can_finish),
    "climb_stairs": (13, lambda r: (r.randint(0, 40),), _stairs),
    "coin_change": (13, lambda r: (sorted(set(r.sample(range(1, 12), r.randint(1, 4)))), r.randint(0, 60)), _coins),
    "lis_length": (13, lambda r: (_ints(r, r.randint(0, 12), 0, 20),), _lis),
    "lcs_length": (13, lambda r: (_word(r, r.randint(0, 9), "abcd"), _word(r, r.randint(0, 9), "abcd")), _lcs),
    "kth_largest": (14, lambda r: (lambda a: (a, r.randint(1, len(a))))(_ints(r, r.randint(1, 12))), lambda a, k: sorted(a)[-k]),
    "merge_intervals": (14, _iv_case, _merge_iv),
    "max_meetings": (14, _iv_case, _meetings),
    "min_platforms": (14, _trains, _platforms),
    "product_except_self": (15, lambda r: (_ints(r, r.randint(1, 8), -5, 5),), _product_except),
    "longest_palindrome": (15, lambda r: (_word(r, r.randint(0, 12), "abc"),), _longest_pal),
    "grid_paths": (15, lambda r: (_grid(r),), _paths),
    "top_k_frequent": (15, lambda r: (lambda a: (a, r.randint(1, len(set(a)))))(_ints(r, r.randint(1, 12), 0, 6)), _topk),
}


def case(name, s, k):
    """Hidden case k of a problem for set s: a tuple of inputs."""
    return PROBLEMS[name][1](random.Random(f"{name}-{int(s)}-{k}"))


def sample(name, s):
    return case(name, s, 0)


def check(fn, name, s, n=25):
    """Runs your function on n hidden cases. Returns (passed, n, first wrong case or None)."""
    ref, ok, wrong = PROBLEMS[name][2], 0, None
    for k in range(n):
        args = case(name, s, k)
        try:
            got = fn(*copy.deepcopy(args))
        except Exception as e:
            got = f"error: {type(e).__name__}"
        want = ref(*copy.deepcopy(args))
        if got == want: ok += 1
        elif wrong is None: wrong = (args, got, want)
    return ok, n, wrong


def report(results):
    """Prints a judge table for [(name, (ok, n, wrong)), ...] and returns how many problems passed every case."""
    full = 0
    for name, (ok, n, wrong) in results:
        full += ok == n
        print(f"{'PASS' if ok == n else 'FAIL'} {name:22s} {ok}/{n} hidden cases")
        if wrong:
            print(f"     first wrong case: input {wrong[0]} -> you gave {wrong[1]!r}, expected {wrong[2]!r}")
    return full
