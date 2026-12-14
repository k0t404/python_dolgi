from collections import defaultdict


def subarraySum(nums, k):
    pref = defaultdict(int)
    pref[0] = 1
    s = 0
    count = 0
    for x in nums:
        s += x
        count += pref[s - k]
        pref[s] += 1
    return count


if __name__ == "__main__":
    print(subarraySum([1, 1, 1], 2))
    print(subarraySum([1, 2, 3], 3))
