class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        prefix = {0:1}
        number,count = 0,0
        for i in range(n):
            number += nums[i]
            complement = number - k

            if complement in prefix:
                count += prefix[complement]

            if number in prefix:
                prefix[number] += 1
            else:
                prefix[number] = 1
        
        return count
        