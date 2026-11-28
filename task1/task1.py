import argparse


def circular_path(size: int, interval: int) -> str:
    starts = []
    position = 0
    step = (interval - 1) % size

    while True:
        starts.append(str(position + 1))
        position = (position + step) % size
        if position == 0:
            return "".join(starts)


def main() -> None:
    parser = argparse.ArgumentParser(description="Вывести пути по двум круговым массивам.")
    parser.add_argument("n1", type=int)
    parser.add_argument("m1", type=int)
    parser.add_argument("n2", type=int)
    parser.add_argument("m2", type=int)
    args = parser.parse_args()

    if min(args.n1, args.m1, args.n2, args.m2) < 1:
        parser.error("размеры массивов и длины интервалов должны быть положительными")

    first_path = circular_path(args.n1, args.m1)
    second_path = circular_path(args.n2, args.m2)
    print(first_path + second_path)


if __name__ == "__main__":
    main()
