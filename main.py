"""Shortest Path Blitz entry: exact directed shortest paths, fast.

Reads the single case in /input (<id>.in), writes one answer per query
to /output/<id>.out: the least total weight of a directed path from s
to t, or -1 when t cannot be reached. Standard input and output are
not used. Weights reach 10^12 and answers pass 2^53, so every distance
is an exact Python int; no float ever touches a weight.

Method: queries are grouped by source, and each distinct source gets
one heapq Dijkstra run that stops as soon as every target asked from
that source has been settled. The reach bound (160,000 over all
sources) means a handful of sources carry almost every test, so
per-source reuse beats per-query search by orders of magnitude, and
repeated query pairs are answered from the same run for free. One
distance array is shared across sources: nodes a run touches are
recorded and reset afterwards, so a test with hundreds of sources on
small graphs never pays O(N) allocation per source. Parsing is a
single map(int, data.split()) over the whole file, which is the
fastest stdlib way to turn the input into ints.
"""

import os
from heapq import heappop, heappush

IN_DIR = "/input"
OUT_DIR = "/output"
UNREACHED = 1 << 62


def solve(data):
    """Answer bytes for one whole case file."""
    nums = list(map(int, data.split()))
    node_count = nums[0]
    edge_count = nums[1]
    query_count = nums[2]

    adjacency = [[] for _ in range(node_count)]
    edge_end = 3 + 3 * edge_count
    for u, v, w in zip(
        nums[3:edge_end:3], nums[4:edge_end:3], nums[5:edge_end:3]
    ):
        adjacency[u].append((v, w))

    # Group query indices by source: source -> [targets], [indices].
    by_source = {}
    pos = edge_end
    for index in range(query_count):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        group = by_source.get(s)
        if group is None:
            by_source[s] = ([t], [index])
        else:
            group[0].append(t)
            group[1].append(index)

    answers = [0] * query_count
    dist = [UNREACHED] * node_count
    touched = []

    for source, (targets, indices) in by_source.items():
        wanted = set(targets)
        wanted.discard(source)
        if wanted:
            remaining = len(wanted)
            dist[source] = 0
            touched.append(source)
            heap = [(0, source)]
            push = heappush
            pop = heappop
            adj = adjacency
            inf = UNREACHED
            mark = touched.append
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if u in wanted:
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] == inf:
                            mark(v)
                        dist[v] = nd
                        push(heap, (nd, v))
        for t, index in zip(targets, indices):
            if t == source:
                answers[index] = 0
            else:
                d = dist[t]
                answers[index] = d if d != UNREACHED else -1
        for node in touched:
            dist[node] = UNREACHED
        del touched[:]

    return ("\n".join(map(str, answers)) + "\n").encode()


def main():
    name = next(n for n in os.listdir(IN_DIR) if n.endswith(".in"))
    with open(os.path.join(IN_DIR, name), "rb") as fh:
        data = fh.read()
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, name[:-3] + ".out"), "wb") as fh:
        fh.write(solve(data))


if __name__ == "__main__":
    main()
