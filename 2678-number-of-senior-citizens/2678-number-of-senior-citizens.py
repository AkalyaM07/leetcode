class Solution:
    def countSeniors(self, details: List[str]) -> int:
        m=len(details)
        c=[]
        for i in details:
            c.append(i[11:13])
        t=0
        for i in c:
            if int(i)>60:
                t+=1
        return t