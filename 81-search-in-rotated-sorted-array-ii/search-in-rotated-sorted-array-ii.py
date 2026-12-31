class Solution(object):
    def search(self, nums, k):
        n=len(nums);
        if n==0:
            return False;
        low=0;
        high=n-1;
        while low<=high:
            mid=low+(high-low)//2;
            if nums[mid]==k:
                return True;
            if nums[low]==nums[mid]==nums[high]:
                low=low+1;
                high=high-1;
            elif nums[low]<=nums[mid]:
                if nums[low]<=k <nums[mid]:
                    high=mid-1;
                else:
                    low=mid+1;
            else:
                if nums[mid]<k<=nums[high]:
                    low=mid+1;
                else:
                    high=mid-1;
        return False;
        
        