class Solution(object):
    def removeDuplicates(self, nums):
        n=len(nums);
        if n==1:
            return 1;
        i=0;
        count=1;
        for j in range(1,n):
            if nums[j]!=nums[i]:
                i+=1;
                nums[i]=nums[j];
                count+=1;
        return count;

        