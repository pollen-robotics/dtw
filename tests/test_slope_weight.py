from itertools import product

from dtw import dtw


def test_path_cost_matches_distance():
    sequences = list(product(range(3), repeat=3))
    for s in (0.5, 1.0, 2.0):
        for x, y in product(sequences, repeat=2):
            dist, cost, _, (p, q) = dtw(x, y, dist=lambda a, b: abs(a - b), s=s)

            total = cost[0, 0]
            for k in range(1, len(p)):
                diagonal = p[k] != p[k - 1] and q[k] != q[k - 1]
                total = total * (1.0 if diagonal else s) + cost[p[k], q[k]]

            assert total == dist, "x={}, y={}, s={}".format(x, y, s)
