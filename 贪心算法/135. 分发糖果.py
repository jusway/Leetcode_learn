from functools import cache
from typing import List

# 记忆化搜索
class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)
        @cache
        def f(i): # 第i号孩子的 最少糖果数目

            ans=1
            if i-1>=0 and ratings[i] > ratings[i - 1]:
                ans=max(f(i-1)+1,ans)

            if i+1<n and ratings[i] > ratings[i +1]:
                ans=max(f(i+1)+1,ans)

            return ans

        return sum(f(i) for i in range(n))



# 动态规划
class Solution:
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)

        left=[1]*n
        for i in range(1,n):
            if ratings[i]>ratings[i-1]:
                left[i]=left[i-1]+1

        right=[1]*n
        for i in range(n-2,-1,-1):
            if ratings[i]>ratings[i+1]:
                right[i]=right[i+1]+1

        dp=[max(left[i],right[i]) for i in range(n)]

        return sum(dp)












