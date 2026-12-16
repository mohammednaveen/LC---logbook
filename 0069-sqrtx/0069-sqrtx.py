class Solution(object):
    def mySqrt(self, x):
        if x < 2:
            return x
        start = 1
        stop = x // 2
        # mid = start + (stop - start) / 2
        while start <= stop:
            mid = (start + stop) // 2
            if (mid * mid) == x:
                return mid
            elif (mid * mid) < x:
                start = mid + 1
            else:
                stop = mid - 1
        return stop

        # # Brute force :
        # if x == 0 or x == 1:
        #     return x
        # i = 2
        # while i * i <= x:
        #     i += 1
        # return i-1
        """
        :type x: int
        :rtype: int
        """
        