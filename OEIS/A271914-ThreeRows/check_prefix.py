"""Finite boundary cases of the three-row argument. No external packages."""
from itertools import combinations

rows = {"X": (0, 1), "Y": (1, 2), "T": (0,), "M": (1,), "B": (2,), "-": ()}


def legal(points, x, y):
    for (u, v), (a, b) in combinations(points, 2):
        if (x-u)*(y-b) == (x-a)*(y-v):
            continue
        if len({(x-u)**2+(y-v)**2, (x-a)**2+(y-b)**2, (a-u)**2+(b-v)**2}) < 3:
            return False
    return True


def check(word, points):
    i = len(word)
    # Test every possible odd board ending at this column.
    if i in (5, 7, 9, 11, 13) and word[-1] in "XY" and word[-2] != "-":
        assert len(points) != i+2, word
    if i == 14:
        assert word.startswith("XBBBBBB"), word
        return
    for c in rows:
        if word[-1] in "XY" and (word[-2] == "-") == (c == "-"):
            continue
        if word[-1] == "-" and word[-2] not in "XY" and c not in "XY":
            continue
        new = points.copy()
        for y in rows[c]:
            if not legal(new, i, y):
                break
            new.append((i, y))
        else:
            check(word+c, new)


check("XB", [(0, 0), (0, 1), (1, 2)])
print("All short boards and length-14 prefixes passed.")
