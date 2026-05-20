def calculate_expression(expression):

    expression = expression.replace("calculate ", "").strip()
    tokens = expression.split()

    result = float(tokens[0])

    i = 1
    while i < len(tokens):
        operator = tokens[i]
        operand = float(tokens[i + 1])

        if operator == '+':
            result += operand
        elif operator == '-':
            result -= operand
        elif operator == '*':
            result *= operand
        elif operator == '/':
            result /= operand
        
        i += 2
    
    return result

t = int(input())

for _ in range(t):
    expression = input().strip()
    result = calculate_expression(expression)

    print(f"{result:.6f}")