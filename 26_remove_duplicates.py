def removeDuplicates(nums):
    k = 0
    for x in nums:
        if k == 0 or x != nums[k - 1]:
            nums[k] = x
            k += 1
    return k


if __name__ == "__main__":
    a = [1, 1, 2]
    k = removeDuplicates(a)
    print(k, a[:k])
