class Solution(object):
    def majorityElement(self, nums):
        majEl=nums[0];
        count=0;
        n=len(nums);
        for i in range(0,n):
            if count==0:
                majEl=nums[i];
                count+=1;
            elif nums[i]!=majEl:
                count-=1;
            else:
                count+=1;
        count1=0;
        for ele in nums:
            if ele ==majEl:
                count1+=1;
        if count1>(n//2):
            return majEl;
        else:
            return -1;
        
        
        