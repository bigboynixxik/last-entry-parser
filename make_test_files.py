import os
from pathlib import Path

def create_test_files():
    # Создаем папку test_data, если её нет
    target_dir = Path("./test_data")
    target_dir.mkdir(exist_ok=True)

    with open(target_dir / "01_normal_log.txt", "w", encoding="utf-8") as f:
        f.write("System boot...\n")
        f.write("Loading modules...\n")
        f.write("LastEntry: 15.05.2023\n")
        f.write("System ready.\n")

    with open(target_dir / "02_spaces_log.txt", "w", encoding="utf-8") as f:
        f.write("User admin logged in.\n")
        f.write("LastEntry:       01.12.2024\n")
        f.write("Action completed.\n")

    with open(target_dir / "03_huge_log.txt", "w", encoding="utf-8") as f:
        for i in range(10000):
            f.write(f"INFO: Log line {i} everything is normal.\n")
        f.write("LastEntry: 28.02.2026\n")

    with open(target_dir / "04_empty_log.txt", "w", encoding="utf-8") as f:
        f.write("Just a normal text file.\n")
        f.write("No dates here.\n")

    with open(target_dir / "05_fake_document.pdf", "w", encoding="utf-8") as f:
        f.write("%PDF-1.4\n%Fake PDF binary data\nLastEntry: 10.10.2010\n")

    with open(target_dir / "06_bad_encoding.txt", "wb") as f:
        f.write(b"Some random binary \xff\xfe bytes\n")
        f.write("LastEntry: 11.11.2011\n".encode('utf-8'))

if __name__ == "__main__":
    create_test_files()