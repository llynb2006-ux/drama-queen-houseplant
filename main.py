def entry_line() -> str:
    return "Two days without water and she's already written her will in fallen leaves."


def main() -> None:
    line = entry_line()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
