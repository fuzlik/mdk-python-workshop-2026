import argparse

from factorial import factorial


def main():
    parser = argparse.ArgumentParser(description="Compute n!")
    parser.add_argument("n", type=int)
    args = parser.parse_args()
    try:
        print(factorial(args.n))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
