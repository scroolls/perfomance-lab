import argparse
from fractions import Fraction
from pathlib import Path


def read_pairs(path: Path) -> list[tuple[Fraction, Fraction]]:
    pairs = []
    with path.open(encoding="utf-8-sig") as source:
        for line_number, line in enumerate(source, start=1):
            if not line.strip():
                continue
            try:
                x, y = line.split()
                pairs.append((Fraction(x), Fraction(y)))
            except (ValueError, ZeroDivisionError) as exc:
                raise ValueError(f"{path}, строка {line_number}: ожидаются два числа") from exc
    return pairs


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Проверить, где лежат точки относительно эллипса."
    )
    parser.add_argument("ellipse", type=Path)
    parser.add_argument("points", type=Path)
    args = parser.parse_args()

    try:
        ellipse = read_pairs(args.ellipse)
        if len(ellipse) != 2:
            raise ValueError("Укажите центр и полуоси эллипса на двух строках.")
        (center_x, center_y), (radius_x, radius_y) = ellipse
        if radius_x <= 0 or radius_y <= 0:
            raise ValueError("Длины полуосей должны быть положительными.")
        points = read_pairs(args.points)
        if not 1 <= len(points) <= 100:
            raise ValueError("В файле должно быть от 1 до 100 точек.")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")

    for x, y in points:
        dx = (x - center_x) / radius_x
        dy = (y - center_y) / radius_y
        distance_squared = dx * dx + dy * dy
        if distance_squared == 1:
            print(0)
        elif distance_squared < 1:
            print(1)
        else:
            print(2)


if __name__ == "__main__":
    main()
