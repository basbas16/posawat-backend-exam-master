"""
เขียนโปรแกรมแปลงตัวเลยเป็นคำอ่านภาษาไทย

[Input]
number: positive number lang from 0 to 10_000_000

[Output]
num_text: string of thai number call

[Example 1]
input = 101
output = หนึ่งร้อยเอ็ด

[Example 2]
input = -1
output = number can not less than 0
"""

TH_DIGITS = ["", "หนึ่ง", "สอง", "สาม", "สี่", "ห้า", "หก", "เจ็ด", "แปด", "เก้า"]
TH_UNITS = ["", "สิบ", "ร้อย", "พัน", "หมื่น", "แสน", "ล้าน"]


class Solution:
    def number_to_thai(self, number: int) -> str:

        if number < 0:
            return "number can not less than 0"

        if number == 0:
            return "ศูนย์"

        if number > 10_000_000:
            return "number exceeds 10,000,000"

        if number == 10_000_000:
            return "สิบล้าน"

        result = ""
        num_str = str(number)
        length = len(num_str)
        for i, digit in enumerate(num_str):
            n = int(digit)
            position = length - i - 1
            if n == 0:
                continue

            if position == 1:
                if n == 1:
                    result += "สิบ"
                elif n == 2:
                    result += "ยี่สิบ"
                else:
                    result += TH_DIGITS[n] + "สิบ"

            elif position == 0:
                if n == 1 and length > 1:
                    result += "เอ็ด"
                else:
                    result += TH_DIGITS[n]

            else:
                result += TH_DIGITS[n] + TH_UNITS[position]

            # print("position", position, "result", result)
        return result


print("0 = ", Solution().number_to_thai(0))
print("1 = ", Solution().number_to_thai(1))
print("10 = ", Solution().number_to_thai(10))
print("100 = ", Solution().number_to_thai(100))
print("101 = ", Solution().number_to_thai(101))
print("1000 = ", Solution().number_to_thai(1000))
print("1111 = ", Solution().number_to_thai(1111))
print("1221 = ", Solution().number_to_thai(1221))
print("10000 = ", Solution().number_to_thai(10000))
print("22222 = ", Solution().number_to_thai(22222))
print("100000 = ", Solution().number_to_thai(100000))
print("1000100 = ", Solution().number_to_thai(1000100))
print("1000101 = ", Solution().number_to_thai(1000101))
print("2222221 = ", Solution().number_to_thai(2222221))
print("2222220 = ", Solution().number_to_thai(2222220))
