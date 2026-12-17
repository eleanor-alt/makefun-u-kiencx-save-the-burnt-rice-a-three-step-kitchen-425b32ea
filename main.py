import os

TEXT = (
    "1. Off the heat now; set the pot on a cold wet towel, lid on 5 minutes to stop the scorch.\n"
    "2. Spoon only the pale top into a warm bowl, stop 1 cm above the crust, never scrape.\n"
    "3. Cover with a clean damp towel 2 minutes to draw off burnt smell, then fluff gently with a fork."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
