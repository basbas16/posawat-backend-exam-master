"""
เขียนโปรแกรมหาจำนวนเลข 0 ที่อยู่ติดกันหลังสุดของค่า factorial โดยห้ามใช้ function from math

[Input]
number: as an integer

[Output]
count: count of tailing zero as an integer

[Example 1]
input = 7
output = 1

[Example 2]
input = -10
output = number can not be negative
"""


class Solution:
    def find_tailing_zeroes(self, number: int) -> int | str:

        if number < 0:
            return "number can not be negative"

        fact = 1
        for num in range(2, number + 1):
            fact *= num

        print(fact)
        str_fact = str(fact)
        zero_count = 0
        for i in range(len(str_fact), 0, -1):
            if str_fact[i - 1] != "0":
                return zero_count

            if str_fact[i - 1] == "0":
                zero_count += 1

        return zero_count


print(Solution().find_tailing_zeroes(-1))
print(Solution().find_tailing_zeroes(2))
print(Solution().find_tailing_zeroes(3))
print(Solution().find_tailing_zeroes(4))
print(Solution().find_tailing_zeroes(5))
print(Solution().find_tailing_zeroes(14))
print(Solution().find_tailing_zeroes(15))
