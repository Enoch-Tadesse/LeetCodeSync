class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        negs = []
        pos = []
        zeros = 0
        for num in nums:
            if num > 0: pos.append(num)
            elif num < 0: negs.append(num)
            else: zeros += 1
        comb = []
        pos.sort()
        negs.sort()
        if len(pos) == 1:
            comb.append(pos[0])
        elif len(pos) > 1:
            comb.extend([pos[-2], pos[-1]])
        if len(negs) == 1:
            comb.append(negs[0])
        elif len(negs) > 1:
            comb.extend([negs[0], negs[1]])
        # len == 3
        n = len(nums)
        ans = float("-inf")
        if n == 3:
            for i in range(3):
                for rep in [-10 ** 5, 10 ** 5]:
                    temp = 1
                    for j in range(3):
                        if j == i:
                            temp *= rep
                        else:
                            temp *= nums[j]
                    ans = max(ans, temp)
        else:
            m = len(comb)
            for i in range(m):
                for j in range(i + 1, m):
                    temp = comb[i] * comb[j]
                    if temp < 0: temp *= -10 ** 5
                    else: temp *= 10 ** 5
                    # print(temp, comb[i], comb[j])
                    ans = max(ans, temp)
        return ans if ans != float("-inf") else 0