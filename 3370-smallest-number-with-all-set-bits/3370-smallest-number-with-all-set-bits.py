class Solution:
    def smallestNumber(self, n: int) -> int:
        for i in range(n,10000):
            b=bin(i)[2:]
            if b.count("1")==len(b):
                return i