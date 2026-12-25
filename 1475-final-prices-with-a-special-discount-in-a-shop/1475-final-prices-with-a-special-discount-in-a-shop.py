class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        ans=[]
        for i in range(len(prices)):
            for j in range(i+1,len(prices)):
                if prices[i]>=prices[j]:
                    ans.append(prices[i]-prices[j])
                    break
            else:
                ans.append(prices[i])
        return ans