# Elevator Excuse — one line for make.fun's elevator bounty.
# The joke: this elevator has a long-standing grudge against the
# passenger in 7B and his treatment of the Close Door button, and
# stopping between floors is its passive-aggressive payback.
import os

LINE = (
    "I parked between 6 and 7 on purpose: the guy in 7B mashes my "
    "Close Door button like it owes him money, so today he gets "
    "time to think about us."
)


def main() -> None:
    # Gate guard: exactly one line, 1-160 characters, or fail loudly here
    # rather than silently handing the judge an invalid entry.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
