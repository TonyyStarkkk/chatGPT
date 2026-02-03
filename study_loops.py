"""Программа для изучения циклов while и for в Python."""


def while_counter(limit: int) -> None:
    """Показывает работу цикла while: счетчик от 1 до limit."""
    print("\nЦикл while: счетчик")
    current = 1
    while current <= limit:
        print(f"Шаг {current}")
        current += 1


def while_sum(limit: int) -> None:
    """Показывает работу while: суммирование от 1 до limit."""
    print("\nЦикл while: суммирование")
    total = 0
    number = 1
    while number <= limit:
        total += number
        number += 1
    print(f"Сумма чисел от 1 до {limit} = {total}")


def for_factorial(value: int) -> None:
    """Показывает работу for: вычисление факториала."""
    print("\nЦикл for: факториал")
    result = 1
    for step in range(1, value + 1):
        result *= step
        print(f"Промежуточный результат после {step}: {result}")
    print(f"Факториал {value}! = {result}")


def for_table(multiplier: int, size: int) -> None:
    """Показывает работу for: таблица умножения."""
    print("\nЦикл for: таблица умножения")
    for item in range(1, size + 1):
        print(f"{multiplier} x {item} = {multiplier * item}")


def read_positive_int(prompt: str) -> int:
    """Считывает положительное целое число от пользователя."""
    while True:
        raw_value = input(prompt).strip()
        if not raw_value:
            print("Введите число, пустая строка не подходит.")
            continue
        if not raw_value.isdigit():
            print("Введите положительное целое число.")
            continue
        number = int(raw_value)
        if number <= 0:
            print("Число должно быть больше нуля.")
            continue
        return number


def main() -> None:
    print("Программа для изучения циклов while и for.")
    limit = read_positive_int("Введите предел для счетчика и суммы: ")
    value = read_positive_int("Введите число для факториала: ")
    multiplier = read_positive_int("Введите множитель для таблицы: ")
    size = read_positive_int("Введите размер таблицы умножения: ")

    while_counter(limit)
    while_sum(limit)
    for_factorial(value)
    for_table(multiplier, size)


if __name__ == "__main__":
    main()
