class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numbers = []

        while tokens:
            current_token = tokens.pop(0)

            if current_token in ["+", "-", "*", "/"]:
                val_2 = numbers.pop()
                val_1 = numbers.pop()

                if current_token == "+":
                    result = val_1 + val_2
                elif current_token == "-":
                    result = val_1 - val_2
                elif current_token == "*":
                    result = val_1 * val_2
                elif current_token == "/":
                    result = int(val_1 / val_2)

                numbers.append(result)
            else:
                numbers.append(int(current_token))

        return numbers.pop()