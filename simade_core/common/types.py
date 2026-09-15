from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Identifier:
    value: str


@dataclass(frozen=True)
class Score:
    value: float
    maximum: float

    def percentage(self) -> float:
        if self.maximum <= 0:
            return 0.0

        return (self.value / self.maximum) * 100
