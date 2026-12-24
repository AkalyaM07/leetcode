class Solution:
    def calPoints(self, operations: list[str]) -> int:
        c=[]
        for i in range(len(operations)):
            if operations[i] not in ['C','D','+']:
                c.append(int(operations[i]))
            elif operations[i]=='C':
                c.pop()
            elif operations[i]=='+':
                c.append(sum(c[-2:]))
            elif operations[i]=='D':
                c.append(int(c[-1])*2)
        return sum(c)