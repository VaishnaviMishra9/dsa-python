class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        numChildren += 1
        time = 0
        while numChildren >0:
            childcandy = min(8,numChildren )
            numChildren -= childcandy
            adultcandy = min(4,numAdults)
            numAdults -= adultcandy
            remaining = 12 - childcandy - adultcandy
            if numChildren > 0:
                extra = min(remaining,numChildren )
                numChildren -= extra
                remaining -= extra 
            if numAdults > 0:
                extra = min(remaining , numChildren )
                numAdults -= extra
            if numChildren == 0:
                return time
            time += 5
        return time
                
        