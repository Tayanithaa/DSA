class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i]+nums[j]==target:
        #             return [i,j]
        # return -1


        d={}
        m=0
        for i in range(len(nums)):
            m=target-nums[i]
            if m not in d:
                d[nums[i]]=i
            else :
                return [d[m],i]