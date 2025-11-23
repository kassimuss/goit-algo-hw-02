BRACKETS_PAIRS = {
    ")": "(",
    "]": "[",
    "}": "{",
}
OPENING_BRACKETS = set(BRACKETS_PAIRS.values())
CLOSING_BRACKETS = set(BRACKETS_PAIRS.keys())


def is_brackets_symmetric(expression: str) -> bool:
    stack = []

    for ch in expression:
        if ch in OPENING_BRACKETS:
            stack.append(ch)
        elif ch in CLOSING_BRACKETS:
            if not stack:
                return False
            top = stack.pop()
            if BRACKETS_PAIRS[ch] != top:
                return False

    return len(stack) == 0


def main():
    expr = input("Введіть вираз з дужками: ")

    if is_brackets_symmetric(expr):
        print("Симетрично")
    else:
        print("Несиметрично")


if __name__ == "__main__":
    main()
