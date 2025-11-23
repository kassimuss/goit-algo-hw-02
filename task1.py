from queue import Queue

queue = Queue()
request_id = 0


def generate_request():
    global request_id
    request_id += 1
    request = f"Заявка №{request_id}"
    queue.put(request)
    print(f"Створено та додано до черги: {request}")


def process_request():
    if not queue.empty():
        request = queue.get()
        print(f"Обробка {request}...")
        print(f"{request} успішно оброблено.")
    else:
        print("Черга пуста. Немає заявок для обробки.")


def main():
    print("Система обробки заявок.")
    print("Натисніть Enter для створення та обробки нової заявки.")
    print("Введіть 'q' та натисніть Enter, щоб вийти з програми.")

    while True:
        cmd = input(">>> ").strip().lower()

        if cmd == "q":
            print("Завершення роботи програми.")
            break

        generate_request()
        process_request()


if __name__ == "__main__":
    main()
