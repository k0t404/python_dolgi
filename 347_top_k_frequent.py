from collections import Counter


def topKFrequent(nums, k):
    c = Counter(nums)
    return [x for x, _ in c.most_common(k)]


if __name__ == "__main__":
    print(topKFrequent([1, 1, 1, 2, 2, 3], 2))
