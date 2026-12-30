class Solution(object):
    def search(self, nums, target):
        n=len(nums);
        if n==0:
            return -1;
        low=0;
        high=n-1;
        while low<=high:
            mid=low+(high-low)//2;
            if nums[mid]==target:
                return mid;
            if nums[low]<=nums[mid]:
                if nums[low]<=target and nums[mid]>=target:
                    high=mid-1
                else:
                    low=mid+1;
            else:
                if nums[mid]<=target and nums[high]>=target:
                    low=mid+1;
                else:
                    high=mid-1;
        return -1;

        
        