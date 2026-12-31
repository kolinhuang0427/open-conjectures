"""Reproduce the counterexample to #7 without constructing a 2^121-square matrix."""
from math import prod


def independent(d, j):
    return prod((1 << d) - (1 << i) for i in range(j))


def mobius(j):
    return (-1)**j * 2**(j*(j-1)//2)


def full_rank(matrix, d):
    """Test injectivity by enumerating all nonzero vectors, only for d <= 3."""
    return all(any(((matrix >> (i*d)) & x).bit_count() % 2 for i in range(d))
               for x in range(1, 1 << d))


def check():
    for d in range(1, 4):
        group = [a for a in range(1 << (d*d)) if full_rank(a, d)]
        if len(group) != independent(d, d):
            raise AssertionError("wrong group size")
        sums = {sum((-1)**((a & b).bit_count()) for b in group) for a in group}
        if sums != {mobius(d)}:
            raise AssertionError("character sum mismatch")
        print(f"d={d}: {len(group)} invertible characters, eigenvalue {mobius(d)}")

    spaces = [1]
    for d in range(12):
        if d:
            spaces = [a + (b << (d-j)) for j, (a, b) in
                      enumerate(zip(spaces + [0], [0] + spaces))]
        if any(v*independent(j, j) != independent(d, j) for j, v in enumerate(spaces)):
            raise AssertionError("basis count and recurrence disagree")
        if sum(mobius(j)*v for j, v in enumerate(spaces)) != (d == 0):
            raise AssertionError("nonzero kernel not cancelled")

    r, g, N = sum(spaces), independent(11, 11), 2**121
    print(f"d=11: r={r}, g={g}, N=2^121")
    if not (N*r)**6 < 17**6 * 2**900 < 2**925 < mobius(11)**6 * g**5:
        raise AssertionError("strict sixth-power gap not obtained")
    print("PASS: the circuit volume is strictly below the Schatten-6/5 norm. #7 is false.")


if __name__ == "__main__":
    check()
