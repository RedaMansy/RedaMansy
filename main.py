from datetime import date

DATE_STARTED = date(2018, 7, 9)
LINE_PREFIX = "- ⚡ Fun fact"


def delta_days():
    return (date.today() - DATE_STARTED).days


def edit_readme(days):
    with open("README.md", encoding="utf-8") as readmefile:
        data = readmefile.readlines()

    for i, line in enumerate(data):
        if line.startswith(LINE_PREFIX):
            data[i] = f"{LINE_PREFIX} **I've been journaling every day for {days} days straight**\n"
            break
    else:
        raise SystemExit(f"Could not find a line starting with {LINE_PREFIX!r} in README.md")

    with open("README.md", "w", encoding="utf-8") as readmefile:
        readmefile.writelines(data)


if __name__ == "__main__":
    edit_readme(delta_days())
