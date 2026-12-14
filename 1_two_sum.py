def twoSum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i


if __name__ == "__main__":
    print(twoSum([2, 7, 11, 15], 9))
