import logging
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

# путь к папке с 1500 файлами
TARGET_DIR = "./test_data"
MAX_WORKERS = os.cpu_count() * 2 or 8

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S"
)

# Ищем строку вида "LastEntry: 15.05.2023", допускаем возможные пробелы
PATTERN = re.compile(r"LastEntry:\s*(\d{2}\.\d{2}\.\d{4})")


def process_file(file_path: Path) -> tuple[str, str | None]:
    """
    Читает один файл и ищет в нем паттерн LastEntry.
    Возвращает кортеж: (имя_файла, найденная_дата или None).
    """
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                if "LastEntry" in line:
                    match = PATTERN.search(line)
                    if match:
                        return file_path.name, match.group(1)

        return file_path.name, None

    except PermissionError:
        logging.warning(f"Нет прав для чтения файла: {file_path.name}")
        return file_path.name, None
    except Exception as e:
        logging.error(
            f"Непредвиденная ошибка при чтении {file_path.name}: {e}")
        return file_path.name, None


def main():
    target_path = Path(TARGET_DIR)

    if not target_path.exists() or not target_path.is_dir():
        logging.error(
            f"Директория '{TARGET_DIR}' не найдена. Пожалуйста, укажите корректный путь.")
        return

    logging.info("Сканирование директории...")
    txt_files = list(target_path.glob("*.txt"))

    if not txt_files:
        logging.warning(f"В директории '{TARGET_DIR}' не найдено .txt файлов.")
        return

    logging.info(f"Найдено .txt файлов для анализа: {len(txt_files)}")

    results = {}
    found_count = 0
    start_time = time.perf_counter()

    logging.info(f"Запуск пула потоков (Workers: {MAX_WORKERS})...")

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        future_to_file = {executor.submit(process_file, path): path for path in
                          txt_files}

        for future in as_completed(future_to_file):
            filename, date_str = future.result()
            if date_str:
                results[filename] = date_str
                found_count += 1

    end_time = time.perf_counter()
    execution_time = end_time - start_time

    logging.info(f"--- РЕЗУЛЬТАТЫ ПОИСКА ---")
    for name, date in results.items():
        print(f"Файл: {name} | Дата: {date}")


    logging.info(f"Успешно обработано файлов: {len(txt_files)}")
    logging.info(f"Найдено записей LastEntry: {found_count}")
    logging.info(f"Общее время выполнения: {execution_time:.4f} секунд")


if __name__ == "__main__":
    main()
