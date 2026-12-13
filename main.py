"""Write one home recipe line (dish + one trick) to /output/entry.txt."""

import os

# 159 characters: within the 1-200 character gate, one line only.
LINE = (
    "Mum's beef rendang: toast grated coconut till caramel-dark, "
    "pound it in at the end, and let the sauce cling — her 'secret spice' "
    "was patience wearing an apron."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
