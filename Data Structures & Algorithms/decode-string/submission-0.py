class Solution:
    def decodeString(self, s: str) -> str:
        stack = []

        for letter in s:
            if letter != "]":
                stack.append(letter)
            else:
                digit = []
                alphabet = []

                while len(stack)>0 and stack[-1] != "[":
                    alphabet.append(stack.pop(-1))

                stack.pop(-1)

                while len(stack)>0 and stack[-1].isdigit() == True:
                    digit.append(stack.pop(-1))

                alphabets = "".join(reversed(alphabet))
                digits = int("".join(reversed(digit)))

                product = digits * alphabets
                stack.append(product)
        return "".join(stack)


    