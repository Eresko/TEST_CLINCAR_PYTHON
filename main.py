import argparse
import csv
import sys
from tabulate import tabulate
from services.config import Config
from services.clickbait_report import ClickbaitReport
from services.read_file import ReadFile


def main():
    parser = argparse.ArgumentParser(description="CLI Парсер из csv файлов")
    parser.add_argument('--files', nargs='+', required=True, help="Пути к CSV файлам")
    parser.add_argument('--report', choices=['clickbait'], required=True, help="Тип отчета")

    args = parser.parse_args()

    repository = ReadFile(args.files)

    cfg = Config()
    if args.report == 'clickbait':
        report_engine = ClickbaitReport(
            ctr_threshold=cfg.CTR_THRESHOLD,
            retention_threshold=cfg.RETENTION_THRESHOLD
        )
    else:
        print("Неизвестный тип отчета.")
        return

    # Процессинг
    try:
        raw_metrics = repository.get_all_metrics()
        result_dates = report_engine.generate(raw_metrics)

        if not result_dates:
            print("Видео, подходящих под критерии, не найдено.")
            return

        # Форматирование вывода
        table = [
            [result_date.title, f"{result_date.ctr}%", f"{result_date.retention_rate}%"]
            for result_date in result_dates
        ]
        print(tabulate(table, headers=["Title", "CTR", "Retention Rate"], tablefmt="grid"))

    except Exception as e:
        print(f"Критическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
