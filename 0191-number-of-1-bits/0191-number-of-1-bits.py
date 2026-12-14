class Solution(object):
    def hammingWeight(self, n):
        f = format(n, "b")
        c = 0
        for i in f:
            if i == "1":
                c += 1
        return c