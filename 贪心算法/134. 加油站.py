


# 暴力解法
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n=len(gas)

        for start in range(n): # 遍历每一个起点
            oil = 0
            for k in range(n): # 走 K 段时
                i=(start+k)%n
                oil=oil+gas[i]-cost[i]
                if oil<0:
                    break
            else:
                return start

        return -1

# 贪心算法
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n=len(gas)

        if sum(gas) < sum(cost):
            return -1

        start, oil = 0, 0
        i=0
        while i < n:
            oil = oil + gas[i] - cost[i]
            if oil < 0:
                start = i + 1
                oil = 0
            i += 1

        return start



# 找最低点
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        n=len(gas)
        diff_array=[gas[i]-cost[i] for i in range(n)]
        if sum(diff_array) < 0:
            return -1

        oil=0
        min_oil=0
        min_index=0
        for i in range(n): # 0,1,2,...,n-1
            oil+=diff_array[i]
            if oil<min_oil:
                min_oil=oil
                min_index=i+1

        return min_index















