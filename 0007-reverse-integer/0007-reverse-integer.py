class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        INT_MAX = 2**31 - 1      #  2147483647
        INT_MIN = -(2**31)       # -2147483648

        sign = -1 if x < 0 else 1
        n = abs(x)
        rev = 0

        while n != 0:
            digit = n % 10
            n //= 10

            # Check overflow before computing rev * 10 + digit
            if sign == 1:
                if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                    return 0
            else:
                # Magnitude limit for negative numbers is 2^31 = 2147483648
                if rev > (2**31) // 10 or (rev == (2**31) // 10 and digit > 8):
                    return 0

            rev = rev * 10 + digit

        return sign * rev
        