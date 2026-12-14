def singleNumber(nums):
    res = 0
    for x in nums:
        res ^= x
    return res


if __name__ == "__main__":
    print(singleNumber([2, 2, 1]))
    print(singleNumber([4, 1, 2, 1, 2]))
