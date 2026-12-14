def findDisappearedNumbers(nums):
    seen = set(nums)
    return [x for x in range(1, len(nums) + 1) if x not in seen]


if __name__ == "__main__":
    print(findDisappearedNumbers([4, 3, 2, 7, 8, 2, 3, 1]))
