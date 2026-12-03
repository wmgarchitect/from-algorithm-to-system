"""Evaluating a postfix expression with a stack, traced."""

OPS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}


def eval_postfix(text: str, trace: bool = False) -> float:
    stack: list[float] = []  # append pushes, pop takes the top
    for token in text.split():
        if token in OPS:
            right = stack.pop()  # popped first: the right operand
            left = stack.pop()
            stack.append(OPS[token](left, right))
        else:
            stack.append(float(token))
        if trace:
            print(f"{token:>4}   {stack}")
    if len(stack) != 1:
        raise ValueError("malformed expression")
    return stack.pop()


print(eval_postfix("12 4.5 * 2 3 * -", trace=True))
print(eval_postfix("12 4.5 2 - *"))
