class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people = sorted(people)
        n = len(people)
        boats = 0
        right = n-1
        left = 0
        while left <= right:
            if people[right] + people[left] <= limit:
                right -= 1
                left += 1
                boats +=1
            else:
                right -= 1
                boats +=1
        return boats