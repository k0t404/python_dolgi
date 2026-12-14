def containsNearbyDuplicate(nums, k):
    seen = {}
    for i, x in enumerate(nums):
        if x in seen and i - seen[x] <= k:
            return True
        seen[x] = i
    return False


if __name__ == "__main__":
    print(containsNearbyDuplicate([1, 2, 3, 1], 3))
    print(containsNearbyDuplicate([1, 2, 3, 1, 2, 3], 2))
