from services.video_metric import VideoMetric
from typing import List, Iterable, Protocol


class ClickbaitReport:

    def __init__(self, ctr_threshold: float, retention_threshold: float):
        self.ctr_threshold = ctr_threshold
        self.retention_threshold = retention_threshold

    def generate(self, metrics: Iterable[VideoMetric]) -> List[VideoMetric]:
        filtered = self._filter_metrics(metrics)
        return self._sort_metrics(filtered)

    def _filter_metrics(self, metrics: Iterable[VideoMetric]) -> List[VideoMetric]:
        return [
            m for m in metrics
            if m.ctr > self.ctr_threshold and m.retention_rate < self.retention_threshold
        ]

    def _sort_metrics(self, metrics: List[VideoMetric]) -> List[VideoMetric]:
        return sorted(metrics, key=lambda x: x.ctr, reverse=True)

