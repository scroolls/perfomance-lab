import argparse
from pathlib import Path


MOVE_LIMIT = 20


def minimum_moves(numbers: list[int]) -> int:
    sorted_numbers = sorted(numbers)
    median = sorted_numbers[len(sorted_numbers) // 2]
    return sum(abs(number - median) for number in sorted_numbers)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Посчитать, сколько ходов нужно, чтобы все числа стали равны."
    )
    parser.add_argument("numbers", type=Path)
    args = parser.parse_args()

    try:
        with args.numbers.open(encoding="utf-8-sig") as source:
            numbers = [int(line) for line in source if line.strip()]
        if not numbers:
            raise ValueError("В файле нет чисел.")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")

    moves = minimum_moves(numbers)
    if moves <= MOVE_LIMIT:
        print(moves)
    else:
        print(
            f"{MOVE_LIMIT} ходов недостаточно для приведения всех элементов массива к одному числу"
        )


if __name__ == "__main__":
    main()
