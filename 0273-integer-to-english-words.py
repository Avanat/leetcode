class Solution(object):
    def numberToWords(self, num):
        if num == 0:
            return "Zero"

        ones = ["", "One", "Two", "Three", "Four", "Five",
                "Six", "Seven", "Eight", "Nine"]

        teens = ["Ten", "Eleven", "Twelve", "Thirteen",
                 "Fourteen", "Fifteen", "Sixteen",
                 "Seventeen", "Eighteen", "Nineteen"]

        tens = ["", "", "Twenty", "Thirty", "Forty",
                "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

        scales = ["", "Thousand", "Million", "Billion"]

        def convert(n):
            if n == 0:
                return ""

            if n < 10:
                return ones[n]

            if n < 20:
                return teens[n - 10]

            if n < 100:
                return tens[n // 10] + (
                    " " + ones[n % 10] if n % 10 else ""
                )

            return ones[n // 100] + " Hundred" + (
                " " + convert(n % 100) if n % 100 else ""
            )

        result = []
        i = 0

        while num > 0:
            part = num % 1000

            if part:
                word = convert(part)

                if scales[i]:
                    word += " " + scales[i]

                result.append(word)

            num //= 1000
            i += 1

        return " ".join(reversed(result))
