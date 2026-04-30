import csv
import sys
from typing import List, Iterable, Protocol
from services.video_metric import VideoMetric


class ReadFile:

    def __init__(self, files: List[str]):
        self.files = files

    def get_all_metrics(self) -> Iterable[VideoMetric]:
        for file_path in self.files:
            try:
                with open(file_path, mode='r', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        yield VideoMetric.from_dict(row)
            except FileNotFoundError:
                print(f"Ошибка: Файла {file_path} нет.", file=sys.stderr)
            except ValueError as e:
                print(f"Ошибка парсинга файла {file_path}: {e}", file=sys.stderr)
