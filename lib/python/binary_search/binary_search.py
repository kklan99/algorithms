def binary_search_iterative(arr, val, left, right):
    """
    Standard iterative binary search. Returns the index of val in arr[left..right],
    or -1 if not found.
    """
    while left <= right:
        mid = left + (right - left) // 2

        if arr[mid] == val:
            return mid

        elif arr[mid] < val:
            left = mid + 1

        else:
            right = mid - 1

    return -1

def binary_search(arr, val, left, right):
    """
    Standard recursive binary search. Returns the index of val in arr[left..right],
    or -1 if not found.
    """
    if left > right:
        return -1

    mid = left + (right - left) // 2

    if arr[mid] == val:
        return mid

    elif arr[mid] < val:
        return binary_search(arr, val, mid + 1, right)

    else:
        return binary_search(arr, val, left, mid - 1)


def lower_bound(arr, val):
    """
    Returns the index of the first element >= val (leftmost insertion point).
    Equivalent to C++ std::lower_bound or Python bisect.bisect_left.
    """
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] < val:
            lo = mid + 1
        else:
            hi = mid
    return lo


def upper_bound(arr, val):
    """
    Returns the index of the first element > val (rightmost insertion point).
    Equivalent to C++ std::upper_bound or Python bisect.bisect_right.
    """
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] <= val:
            lo = mid + 1
        else:
            hi = mid
    return lo


def search_range(arr, val):
    """
    Given a sorted array with possible duplicates, returns (first, last) indices
    of val. Returns (-1, -1) if val is not present.

    Runs in O(log n) by using lower_bound and upper_bound.
    """
    lo = lower_bound(arr, val)
    if lo == len(arr) or arr[lo] != val:
        return (-1, -1)
    hi = upper_bound(arr, val) - 1
    return (lo, hi)


def search_rotated(arr, val):
    """
    Search for val in a sorted array that has been rotated at an unknown pivot.
    For example, [4, 5, 6, 7, 0, 1, 2] is a rotation of [0, 1, 2, 4, 5, 6, 7].
    Assumes no duplicates. Returns the index of val, or -1 if not found.

    Runs in O(log n).
    """
    lo, hi = 0, len(arr) - 1

    while lo <= hi:
        mid = lo + (hi - lo) // 2

        if arr[mid] == val:
            return mid

        if arr[lo] <= arr[mid]:
            if arr[lo] <= val < arr[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:
            if arr[mid] < val <= arr[hi]:
                lo = mid + 1
            else:
                hi = mid - 1

    return -1


def find_peak(arr):
    """
    Find a peak element in an array where arr[i] != arr[i+1] for all valid i.
    A peak element is strictly greater than its neighbours.
    Returns the index of any peak element.

    Runs in O(log n).
    """
    lo, hi = 0, len(arr) - 1

    while lo < hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] < arr[mid + 1]:
            lo = mid + 1
        else:
            hi = mid

    return lo


def find_min_rotated(arr):
    """
    Find the minimum element in a sorted array that has been rotated.
    Assumes no duplicates. Returns the minimum value.

    Runs in O(log n).
    """
    lo, hi = 0, len(arr) - 1

    while lo < hi:
        mid = lo + (hi - lo) // 2
        if arr[mid] > arr[hi]:
            lo = mid + 1
        else:
            hi = mid

    return arr[lo]


def test():
    # --- Standard binary search (iterative & recursive) ---
    a1 = [1, 3, 5, 7, 9, 10]
    l1 = len(a1)
    assert 0 == binary_search_iterative(a1, 1, 0, l1 - 1)
    assert 0 == binary_search(a1, 1, 0, l1 - 1)

    assert 4 == binary_search_iterative(a1, 9, 0, l1 - 1)
    assert 4 == binary_search(a1, 9, 0, l1 - 1)

    assert -1 == binary_search_iterative(a1, 4, 0, l1 - 1)
    assert -1 == binary_search(a1, 4, 0, l1 - 1)

    # --- Lower bound ---
    a2 = [1, 2, 2, 2, 3, 5]
    assert lower_bound(a2, 2) == 1
    assert lower_bound(a2, 3) == 4
    assert lower_bound(a2, 0) == 0
    assert lower_bound(a2, 6) == 6
    assert lower_bound([], 1) == 0

    # --- Upper bound ---
    assert upper_bound(a2, 2) == 4
    assert upper_bound(a2, 3) == 5
    assert upper_bound(a2, 0) == 0
    assert upper_bound(a2, 5) == 6

    # --- Search range (first & last occurrence) ---
    assert search_range(a2, 2) == (1, 3)
    assert search_range(a2, 5) == (5, 5)
    assert search_range(a2, 4) == (-1, -1)
    assert search_range([1], 1) == (0, 0)

    # --- Search in rotated sorted array ---
    a3 = [4, 5, 6, 7, 0, 1, 2]
    assert search_rotated(a3, 0) == 4
    assert search_rotated(a3, 4) == 0
    assert search_rotated(a3, 7) == 3
    assert search_rotated(a3, 3) == -1
    assert search_rotated([1], 1) == 0

    # --- Find peak element ---
    assert find_peak([1, 2, 3, 1]) in (2,)
    assert find_peak([1, 2, 1, 3, 5, 6, 4]) in (1, 5)
    assert find_peak([5, 3, 1]) == 0

    # --- Find minimum in rotated sorted array ---
    assert find_min_rotated([3, 4, 5, 1, 2]) == 1
    assert find_min_rotated([4, 5, 6, 7, 0, 1, 2]) == 0
    assert find_min_rotated([1, 2, 3]) == 1
    assert find_min_rotated([2, 1]) == 1

    print("All tests pass!")

if __name__ == '__main__':
    test()