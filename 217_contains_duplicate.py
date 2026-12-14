def containsDuplicate(nums):
    return len(nums) != len(set(nums))


if __name__ == "__main__":
    print(containsDuplicate([1, 2, 3, 1]))
    print(containsDuplicate([1, 2, 3, 4]))
