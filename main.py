"""Shortest Path Blitz — exact single-source shortest paths, fastest CPU wins.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
File I/O only: standard input is closed and standard output is not read
when graded, so nothing is printed.

Algorithm: heapq Dijkstra, one run per distinct query source, stopping as
soon as every target asked from that source is settled. Distances live in
versioned arrays (no O(N) reset per source — the many-sources hidden test
has ~300-460 sources). Exact Python ints throughout: path totals reach
~1e16, past what a float holds exactly, so no floats anywhere.
"""

import os
from heapq import heappush, heappop

INF = 1 << 62  # > any possible path: at most (N-1) edges of at most 1e12


def main():
    in_dir = os.environ.get("SPB_INPUT_DIR", "/input")
    out_dir = os.environ.get("SPB_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source: source -> {target: [query indices]}
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        else:
            lst = d.get(t)
            if lst is None:
                d[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    dist = [INF] * n
    tmark = [0] * n
    token = 0

    for s, tmap in by_src.items():
        token += 1
        targets = {}
        for t, qilist in tmap.items():
            if t == s:
                for qi in qilist:
                    ans[qi] = 0
            else:
                targets[t] = qilist
                tmark[t] = token
        remaining = len(targets)
        if not remaining:
            continue
        if not adj[s]:
            continue  # nothing reachable from s; the rest stay -1

        # Touched-list reset (P1): dist holds INF for untouched nodes, so the
        # relax check is a single comparison; nodes touched this source are
        # reset to INF afterwards. No `seen` array, no per-relax check.
        # `touched` only records FIRST touches (dist[v] == INF), so the
        # reset loop is O(distinct nodes), not O(improving relaxations).
        touched = []
        dist[s] = 0
        touched.append(s)
        heap = [(0, s)]
        push = heappush
        pop = heappop
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u]:
                continue
            if tmark[u] == token:
                for qi in targets[u]:
                    ans[qi] = d
                remaining -= 1
                if not remaining:
                    break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    if dist[v] == INF:
                        touched.append(v)
                    dist[v] = nd
                    push(heap, (nd, v))
        for v in touched:
            dist[v] = INF

    # Grader convention: input <id>.in -> output <id>.out. Writing the input
    # filename would leave the scorer with "no output, fails the case".
    case_id = name[:-3] if name.endswith(".in") else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
