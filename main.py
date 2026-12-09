import os

ENTRY = "My stomach growled through my grandfather's eulogy, so now I eat a gas-station ham sandwich before funerals, because grief apparently gets hungry too."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
