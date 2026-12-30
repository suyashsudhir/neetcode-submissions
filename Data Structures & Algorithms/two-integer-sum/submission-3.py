class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ## optimal solution where we eliminate the extra work
        # by storing the current element in a map with its index
        # because it is given that only one solution exists, it means ith 
        # element can only pair with only one other element in the list 
        # so, putting x in map ensures that the remaining element is also 
        # in the map already 
        seen = {}
        for i in range(len(nums)):
            remaining = target - nums[i]
            if (remaining in seen):
                return [seen[remaining], i]
            seen[nums[i]] = i

        return [-1, -1]
        