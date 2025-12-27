class Solution:
    def firstUniqChar(self, s: str) -> int:
        d = {}
        for i in range(len(s)):
            if s[i] in d:
                d[s[i]] += 1
            else:
                d[s[i]] = 1

        for key, value in d.items():
            if value == 1:
                return s.index(key)

        return -1


s = input("enter the string: ")
obj = Solution()
print(obj.firstUniqChar(s))

