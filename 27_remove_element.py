def removeElement(nums, val):
    k = 0
    for x in nums:
        if x != val:
            nums[k] = x
            k += 1
    return k


if __name__ == "__main__":
    a = [3, 2, 2, 3]
    k = removeElement(a, 3)
    print(k, a[:k])
