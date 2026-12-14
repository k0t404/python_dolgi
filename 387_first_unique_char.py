from collections import Counter


def firstUniqChar(s):
    c = Counter(s)
    for i, ch in enumerate(s):
        if c[ch] == 1:
            return i
    return -1


if __name__ == "__main__":
    print(firstUniqChar("leetcode"))
    print(firstUniqChar("loveleetcode"))
