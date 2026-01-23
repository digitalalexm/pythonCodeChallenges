# String to Integer (atoi)
# Medium
# Topics
# premium lock icon
# Companies
# Implement the myAtoi(string s) function, which converts a string to a 32-bit signed integer.

# The algorithm for myAtoi(string s) is as follows:

# Whitespace: Ignore any leading whitespace (" ").
# Signedness: Determine the sign by checking if the next character is '-' or '+', assuming positivity if neither present.
# Conversion: Read the integer by skipping leading zeros until a non-digit character is encountered or the end of the string is reached. If no digits were read, then the result is 0.
# Rounding: If the integer is out of the 32-bit signed integer range [-231, 231 - 1], then round the integer to remain in the range. Specifically, integers less than -231 should be rounded to -231, and integers greater than 231 - 1 should be rounded to 231 - 1.
# Return the integer as the final result

class Solution:
    def myAtoi(self, s) -> int:
        numberIndex = {
            '0' : 0,
            '1' : 1,
            '2' : 2,
            '3' : 3,
            '4' : 4,
            '5' : 5,
            '6' : 6,
            '7' : 7,
            '8' : 8,
            '9' : 9,
        }

        s = s.strip()
        sign = 1

        if len( s ) == 0:
            return 0

        if s[ 0 ] == '-':
            sign = -1
            s = s[1:]
        elif s[ 0 ] == '+':
            s = s[1:]

        if len( s ) == 0:
            return 0

        ret = 0
        for c in s:
            if c not in numberIndex:
                break
            ret = ret * 10 + numberIndex[ c ]

        return max(-2147483648, min(sign * ret, 2147483647))


solution = Solution()
ret = solution.myAtoi("    -12")
if ret != -12 :
    print( "Conversion failed!! i got " + str( ret ) )

ret = solution.myAtoi("1337c0d3")
if ret != 0 :
    print( "It should be 0 , there is a non digit character" )

ret = solution.myAtoi("0-1")
if ret != 0 :
    print( "It should be 0 , there is the - character at position 2" )

ret = solution.myAtoi("+-12")
if ret != 0 :
    print( "+-12 should 0" )