from dataclasses import dataclass


@dataclass(frozen=True)
class VideoMetric:
    """Доменная модель метрик видео."""
    title: str
    ctr: float
    retention_rate: float

    @classmethod
    def from_dict(cls, data: dict) -> 'VideoMetric':
        """Фабричный метод для создания из строки CSV с валидацией типов."""
        try:
            return cls(
                title=data['title'],
                ctr=float(data['ctr']),
                retention_rate=float(data['retention_rate'])
            )
        except (KeyError, ValueError) as e:
            raise ValueError(f"Ошибка валидации данных: {e}")