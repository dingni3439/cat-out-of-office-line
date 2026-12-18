"""Print a cat's out-of-office auto-reply as one short funny line."""


def main() -> None:
    line = (
        "Out of office until my human returns: I am asleep on the "
        "warm laptop, and urgent matters will be knocked off the "
        "counter by importance."
    )
    assert "\n" not in line
    print(line)


if __name__ == "__main__":
    main()
