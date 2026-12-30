class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_container = set()
        for x in nums:
            if x in set_container:
                return True
            set_container.add(x)
        return False