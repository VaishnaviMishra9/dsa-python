
class Solution:
    def calculateScore(self, word: str, chars: str, limits: List[int]) -> int:

        ans = 0

        for i in range(len(chars)):

            ch = chars[i]
            limit = limits[i]

            count = word.count(ch)

            ans += min(count, limit)

        return ans
