
import re


# ==========================================
# 1. Operator Definitions
# ==========================================

OPERATORS = {
    '+': {'precedence': 1, 'associativity': 'left', 'arity': 2},
    '-': {'precedence': 1, 'associativity': 'left', 'arity': 2},
    '*': {'precedence': 2, 'associativity': 'left', 'arity': 2},
    '/': {'precedence': 2, 'associativity': 'left', 'arity': 2},
    '^': {'precedence': 4, 'associativity': 'right', 'arity': 2},
    '**': {'precedence': 4, 'associativity': 'right', 'arity': 2},
    'u+': {'precedence': 3, 'associativity': 'right', 'arity': 1},
    'u-': {'precedence': 3, 'associativity': 'right', 'arity': 1}
}


# ==========================================
# 2. Tokenization
# ==========================================

def tokenize(expression):

    if not isinstance(expression, str):
        raise TypeError("Expression must be a string.")

    if not expression.strip():
        raise ValueError("Expression cannot be empty.")

    pattern = r'\d+(?:\.\d*)?|\.\d+|\*\*|[+\-*/^()]'

    tokens = []
    position = 0

    while position < len(expression):

        if expression[position].isspace():
            position += 1
            continue

        match = re.match(pattern, expression[position:])

        if match is None:
            raise ValueError(
                f"Invalid character: {expression[position]}"
            )

        token = match.group()
        tokens.append(token)
        position += len(token)

    return tokens


# ==========================================
# 3. Infix to Postfix Conversion
# ==========================================

def infix_to_postfix(expression):

    tokens = tokenize(expression)

    output = []
    stack = []

    expect_operand = True

    for token in tokens:

        # Number
        if re.fullmatch(r'\d+(?:\.\d*)?|\.\d+', token):

            if not expect_operand:
                raise ValueError(
                    "Missing operator between operands."
                )

            output.append(token)
            expect_operand = False

        # Opening parenthesis
        elif token == '(':

            if not expect_operand:
                raise ValueError(
                    "Missing operator before opening parenthesis."
                )

            stack.append(token)
            expect_operand = True

        # Closing parenthesis
        elif token == ')':

            if expect_operand:
                raise ValueError(
                    "Invalid or empty parentheses."
                )

            while stack and stack[-1] != '(':
                output.append(stack.pop())

            if not stack:
                raise ValueError("Mismatched parentheses.")

            stack.pop()
            expect_operand = False

        # Operators
        elif token in OPERATORS:

            # Unary operators
            if expect_operand:

                if token not in ('+', '-'):
                    raise ValueError(
                        "Operator is missing an operand."
                    )

                if token == '+':
                    stack.append('u+')
                else:
                    stack.append('u-')

                continue

            current = token

            while stack and stack[-1] in OPERATORS:

                top = stack[-1]

                current_precedence = OPERATORS[current]['precedence']
                top_precedence = OPERATORS[top]['precedence']

                should_pop = (
                    top_precedence > current_precedence
                    or (
                        top_precedence == current_precedence
                        and OPERATORS[current]['associativity'] == 'left'
                    )
                )

                if should_pop:
                    output.append(stack.pop())
                else:
                    break

            stack.append(current)
            expect_operand = True

        else:
            raise ValueError(f"Invalid token: {token}")

    if expect_operand:
        raise ValueError("Expression ends with an operator.")

    # Empty remaining stack
    while stack:

        top = stack.pop()

        if top in ('(', ')'):
            raise ValueError("Mismatched parentheses.")

        output.append(top)

    return output


# ==========================================
# 4. Postfix to Prefix Conversion
# ==========================================

def postfix_to_prefix(postfix):

    stack = []

    for token in postfix:

        if token not in OPERATORS:

            stack.append(token)

        else:

            arity = OPERATORS[token]['arity']

            if len(stack) < arity:
                raise ValueError(
                    "Invalid postfix expression."
                )

            if arity == 1:

                operand = stack.pop()

                node = (token, operand, None)

            else:

                right = stack.pop()
                left = stack.pop()

                node = (token, left, right)

            stack.append(node)

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression.")

    root = stack.pop()

    # Preorder Traversal
    prefix = []
    traversal_stack = [root]

    while traversal_stack:

        node = traversal_stack.pop()

        if isinstance(node, str):

            prefix.append(node)

        else:

            operator, left, right = node

            prefix.append(operator)

            if right is not None:
                traversal_stack.append(right)

            traversal_stack.append(left)

    return prefix


# ==========================================
# 5. Postfix Evaluation
# ==========================================

def evaluate_postfix(postfix):

    stack = []

    for token in postfix:

        if token not in OPERATORS:

            stack.append(float(token))

        else:

            arity = OPERATORS[token]['arity']

            if len(stack) < arity:
                raise ValueError(
                    "Invalid postfix expression."
                )

            # Unary operators
            if arity == 1:

                operand = stack.pop()

                if token == 'u-':
                    result = -operand
                else:
                    result = operand

            # Binary operators
            else:

                right = stack.pop()
                left = stack.pop()

                if token == '+':
                    result = left + right

                elif token == '-':
                    result = left - right

                elif token == '*':
                    result = left * right

                elif token == '/':

                    if right == 0:
                        raise ZeroDivisionError(
                            "Division by zero is not allowed."
                        )

                    result = left / right

                elif token in ('^', '**'):
                    result = left ** right

                else:
                    raise ValueError("Unknown operator.")

            stack.append(result)

    if len(stack) != 1:
        raise ValueError("Invalid postfix expression.")

    return stack[0]


# ==========================================
# 6. Prefix Evaluation
# ==========================================

def evaluate_prefix(prefix):

    stack = []

    for token in reversed(prefix):

        if token not in OPERATORS:

            stack.append(float(token))

        else:

            arity = OPERATORS[token]['arity']

            if len(stack) < arity:
                raise ValueError(
                    "Invalid prefix expression."
                )

            # Unary operators
            if arity == 1:

                operand = stack.pop()

                if token == 'u-':
                    result = -operand
                else:
                    result = operand

            # Binary operators
            else:

                left = stack.pop()
                right = stack.pop()

                if token == '+':
                    result = left + right

                elif token == '-':
                    result = left - right

                elif token == '*':
                    result = left * right

                elif token == '/':

                    if right == 0:
                        raise ZeroDivisionError(
                            "Division by zero is not allowed."
                        )

                    result = left / right

                elif token in ('^', '**'):
                    result = left ** right

                else:
                    raise ValueError("Unknown operator.")

            stack.append(result)

    if len(stack) != 1:
        raise ValueError("Invalid prefix expression.")

    return stack[0]


# ==========================================
# 7. Main Calculator
# ==========================================

def calculator():

    print("=" * 50)
    print("          STACK BASED CALCULATOR")
    print("=" * 50)

    print("Supported operators: +  -  *  /  ^  **")
    print("Supported parentheses: ( )")
    print()

    expression = input("Enter an infix expression: ")

    try:

        # Infix to Postfix
        postfix = infix_to_postfix(expression)

        # Postfix to Prefix
        prefix = postfix_to_prefix(postfix)

        # Evaluate Postfix
        result_postfix = evaluate_postfix(postfix)

        # Evaluate Prefix
        result_prefix = evaluate_prefix(prefix)

        # Compare both results
        if abs(result_postfix - result_prefix) > 1e-10:
            raise ArithmeticError(
                "Calculation results do not match."
            )

        print("\n" + "=" * 50)

        print("Original expression:")
        print(expression)

        print("\nPostfix expression:")
        print(" ".join(postfix))

        print("\nPrefix expression:")
        print(" ".join(prefix))

        print("\nResult:")
        print(result_postfix)

        print("=" * 50)

    except (
        ValueError,
        TypeError,
        ZeroDivisionError,
        OverflowError,
        ArithmeticError
    ) as error:

        print("\nError:", error)


# ==========================================
# 8. Program Execution
# ==========================================

if __name__ == "__main__":
    calculator()
