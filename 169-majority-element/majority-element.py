class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        dic = {}
        for i in nums:
            if i not in dic:
                dic[i]= 1
            else:
                dic[i] += 1
        max_value = max(dic,key = dic.get)
        return max_value