import pytest
from services.video_metric import VideoMetric
from services.clickbait_report import ClickbaitReport


def test_clickbait_report_filtering():
    # Тестовые данные
    metrics = [
        VideoMetric("Clickbait Video", 20.0, 30.0),  # (CTR > 15, Ret < 40) Проходит
        VideoMetric("Good Video", 10.0, 50.0),  # (CTR < 15, Ret > 40)  Не пройдет
        VideoMetric("Eminem in RUssia", 55.0, 20.0),  # (CTR > 15, Ret < 40) Проходит
        VideoMetric("Viral but boring", 25.0, 45.0),  # (CTR > 15, Ret > 40) Не пройдет
        VideoMetric("Hahashechki", 16.0, 15.0),  # (CTR > 15, Ret < 40) Проходит
    ]

    report = ClickbaitReport(ctr_threshold=15.0, retention_threshold=40.0)
    result = report.generate(metrics)

    assert len(result) == 3
    assert result[0].title == "Eminem in RUssia"


def test_clickbait_report_sorting():
    metrics = [
        VideoMetric("Low CTR", 16.0, 30.0),
        VideoMetric("High CTR", 25.0, 30.0),
    ]

    report = ClickbaitReport(ctr_threshold=15.0, retention_threshold=40.0)
    result = report.generate(metrics)

    # Проверяем сортировку по убыванию CTR
    assert result[0].ctr == 25.0
    assert result[1].ctr == 16.0


def test_clickbait_report_empty_data():
    report = ClickbaitReport(ctr_threshold=15.0, retention_threshold=40.0)
    result = report.generate([])
    assert result == []