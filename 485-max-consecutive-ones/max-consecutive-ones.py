class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        maxcou=0;
        count=0;
        for ele in nums:
            if ele==0:
                maxcou=max(count,maxcou);
                count=0;
            else:
                count+=1;
        return max(maxcou,count);
        