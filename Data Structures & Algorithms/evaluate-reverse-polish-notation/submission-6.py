class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        numbers = []
        while tokens:
            current_token = tokens.pop(0)

            if current_token == "+":
                number1 = numbers.pop()
                number2 = numbers.pop()
                result = number2 + number1
                numbers.append(result)
            elif current_token == "-":
                number1 = numbers.pop()
                number2 = numbers.pop()
                result = number2 - number1
                numbers.append(result)
            elif current_token == "*":
                number1 = numbers.pop()
                number2 = numbers.pop()
                result = number2 * number1
                numbers.append(result)
            elif current_token == "/":
                number1 = numbers.pop()
                number2 = numbers.pop()
                result = int(number2 / number1)
                numbers.append(result)
            else:
                numbers.append(int(current_token))
            
        return numbers.pop()



    

      




        