import os

ENTRY = 'The houseplant remembered every vacation I forgot to water it — and forgave me slower than the fern.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
