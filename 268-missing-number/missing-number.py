class Solution(object):
    def missingNumber(self, nums):
        n=len(nums);
        if n==0:
            return 0;
        sum1=0;
        for ele in nums:
            sum1+=ele;
        return n*(n+1)//2 -(sum1);
        