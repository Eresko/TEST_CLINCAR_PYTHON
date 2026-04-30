from typing import List, Iterable, Protocol
from services.video_metric import VideoMetric


class ReportGenerator(Protocol):
    """Интерфейс для различных стратегий отчетов (Strategy Pattern)."""

    def generate(self, metrics: Iterable[VideoMetric]) -> List[VideoMetric]:
        ...
