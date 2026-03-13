"""
เขียบนโปรแกรมแปลงตัวเลยเป็นตัวเลข roman

[Input]
number: list of numbers

[Output]
roman_text: roman number

[Example 1]
input = 101
output = CI

[Example 2]
input = -1
output = number can not less than 0
"""

roman_table_mapping = [
    # ("M", 1_000_000),
    # ("_C_M", 900_000),
    # ("_D", 500_000),
    # ("_C_D", 400_000),
    # ("_C", 100_000),
    # ("_X_C", 90_000),
    # ("_L", 50_000),
    # ("_X_L", 40_000),
    # ("_X", 10_000),
    # ("_I_X", 9_000),
    # ("_V", 5_000),
    # ("_I_V", 4_000),
    ("M", 1_000),
    ("CM", 900),
    ("D", 500),
    ("CD", 400),
    ("C", 100),
    ("XC", 90),
    ("L", 50),
    ("XL", 40),
    ("X", 10),
    ("IX", 9),
    ("V", 5),
    ("IV", 4),
    ("I", 1),
]


class Solution:
    def number_to_roman(self, number: int) -> str:

        if number < 0:
            return "number can not less than 0"

        if number > 3999:
            return "number cannot be exceed than 3999"

        result = ""
        for symbol, value in roman_table_mapping:
            while number >= value:
                result += symbol
                number -= value
        return result


print("number 20 = ", Solution().number_to_roman(20))
print("number 102 = ", Solution().number_to_roman(102))
print("number 1202 = ", Solution().number_to_roman(1202))
print("number 1222 = ", Solution().number_to_roman(1222))
print("number 3499 = ", Solution().number_to_roman(3499))
print("number 3999 = ", Solution().number_to_roman(3999))
print("number 12000 = ", Solution().number_to_roman(12000))
print("number 124020 = ", Solution().number_to_roman(124020))
print("number 2343204 = ", Solution().number_to_roman(2343204))
