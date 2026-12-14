from collections import Counter


def intersect(nums1, nums2):
    c1 = Counter(nums1)
    res = []
    for x in nums2:
        if c1[x] > 0:
            res.append(x)
            c1[x] -= 1
    return res


if __name__ == "__main__":
    print(intersect([1, 2, 2, 1], [2, 2]))
