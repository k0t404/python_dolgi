def longestConsecutive(nums):
    s = set(nums)
    best = 0
    for x in s:
        if x - 1 not in s:
            length = 1
            while x + length in s:
                length += 1
            best = max(best, length)
    return best


if __name__ == "__main__":
    print(longestConsecutive([100, 4, 200, 1, 3, 2]))
