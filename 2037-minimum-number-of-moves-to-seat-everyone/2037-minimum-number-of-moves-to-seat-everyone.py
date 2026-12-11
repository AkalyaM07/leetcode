class Solution:
    def minMovesToSeat(self, seats: list[int], students: list[int]) -> int:
        a=sorted(seats)
        b=sorted(students)
        c=0
        for i in range(len(a)):
            c+=abs(a[i]-b[i])
        return c