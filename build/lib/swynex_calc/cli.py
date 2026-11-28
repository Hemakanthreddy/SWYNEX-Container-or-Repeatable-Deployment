import sys

from swynex_calc import __version__
from swynex_calc.calculator import calculate


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args in (["-v"], ["--version"]):
        print(f"swynex-calc {__version__}")
        return 0
    if len(args) != 3:
        print("Usage: swynex-calc <number> <operator> <number>")
        return 2
    try:
        result = calculate(float(args[0]), args[1], float(args[2]))
    except ValueError as err:
        print(f"Error: {err}")
        return 1
    print(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
