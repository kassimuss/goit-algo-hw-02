from collections import deque


def is_palindrome(text: str) -> bool:
    filtered = "".join(ch.lower() for ch in text if not ch.isspace())

    chars = deque(filtered)

    while len(chars) > 1:
        left = chars.popleft()
        right = chars.pop()
        if left != right:
            return False

    return True


def main():
    text = input("Введіть рядок для перевірки: ")

    if is_palindrome(text):
        print("Рядок є паліндромом.")
    else:
        print("Рядок не є паліндромом.")


if __name__ == "__main__":
    main()