"""Q2. Group decision codes in place.

A decision service returns codes 0 (approve), 1 (manual review), 2 (decline).
Rearrange the list IN PLACE so all 0s come first, then 1s, then 2s,
in ONE pass with O(1) extra space.

Approach: Dutch national flag, three pointers.
    decisions[0 : lo]      -> all 0s   (done)
    decisions[lo : mid]    -> all 1s   (done)
    decisions[mid : hi+1]  -> unchecked
    decisions[hi+1 :]      -> all 2s   (done)
Look at decisions[mid]:
    0 -> swap it to lo, advance lo and mid
    1 -> already in the right zone, advance mid
    2 -> swap it to hi, move hi back, DON'T advance mid
         (the value swapped in from hi hasn't been checked yet)
Stop when mid passes hi. O(n) time, O(1) extra space.
"""


def partition(decisions):
    lo, mid, hi = 0, 0, len(decisions) - 1
    while mid <= hi:
        d = decisions[mid]
        if d == 0:
            decisions[lo], decisions[mid] = decisions[mid], decisions[lo]
            lo += 1
            mid += 1
        elif d == 1:
            mid += 1
        elif d == 2:
            decisions[mid], decisions[hi] = decisions[hi], decisions[mid]
            hi -= 1  # do not advance mid: the swapped-in value is unchecked
        else:
            raise ValueError(f"invalid decision code {d!r} at index {mid}")
    return decisions


if __name__ == "__main__":
    import random

    # Worked example
    xs = [2, 0, 2, 1, 1, 0]
    result = partition(xs)
    assert result == [0, 0, 1, 1, 2, 2], result
    assert result is xs, "must sort in place, not return a new list"

    # Edge cases
    assert partition([]) == []
    assert partition([2]) == [2]
    assert partition([2, 0]) == [0, 2]
    assert partition([1, 2, 0]) == [0, 1, 2]    # catches advancing mid after a hi swap
    assert partition([1, 0]) == [0, 1]          # catches mid < hi (skipping the last element)
    assert partition([0, 0, 0]) == [0, 0, 0]
    assert partition([2, 2, 1, 1, 0, 0]) == [0, 0, 1, 1, 2, 2]  # reversed

    # Bad input is rejected instead of silently treated as a decline
    try:
        partition([0, 3, 1])
        raise AssertionError("expected ValueError")
    except ValueError:
        pass

    # Randomized check against Python's sort
    for _ in range(500):
        xs = [random.randint(0, 2) for _ in range(random.randint(0, 12))]
        assert partition(xs[:]) == sorted(xs), xs
    print("q2 ok")
