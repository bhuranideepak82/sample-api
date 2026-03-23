from __future__ import annotations

from pathlib import Path

from app.models.state_population import StatePopulation


class StatePopulationRepository:
    """Reads US state / district population rows from the sample text file."""

    def __init__(self, file_path: str | Path | None = None) -> None:
        default = Path(__file__).resolve().parent.parent.parent / "us-states-population.txt"
        self._file_path = Path(file_path) if file_path is not None else default

    def get_file_path(self) -> Path:
        return self._file_path

    def read_raw_lines(self) -> list[str]:
        if not self._file_path.is_file():
            raise FileNotFoundError(f"Data file not found: {self._file_path}")
        text = self._file_path.read_text(encoding="utf-8")
        return text.splitlines()

    @staticmethod
    def _parse_data_line(line: str) -> StatePopulation | None:
        stripped = line.strip()
        if not stripped:
            return None
        if stripped.startswith("---") or stripped.startswith("State /"):
            return None
        if stripped.lower().startswith("note:"):
            return None
        parts = stripped.rsplit(None, 1)
        if len(parts) != 2:
            return None
        name, pop_token = parts[0].strip(), parts[1].strip()
        digits = pop_token.replace(",", "")
        if not digits.isdigit():
            return None
        return StatePopulation(state=name, population=int(digits))

    def parse_all(self) -> list[StatePopulation]:
        rows: list[StatePopulation] = []
        for line in self.read_raw_lines():
            row = self._parse_data_line(line)
            if row is not None:
                rows.append(row)
        return rows

    def get_all(self) -> list[StatePopulation]:
        return self.parse_all()

    def get_by_name(self, state_name: str) -> StatePopulation | None:
        target = state_name.strip().casefold()
        if not target:
            return None
        for row in self.get_all():
            if row.state.casefold() == target:
                return row
        return None

    def search_by_name_contains(self, query: str) -> list[StatePopulation]:
        q = query.strip().casefold()
        if not q:
            return []
        return [row for row in self.get_all() if q in row.state.casefold()]

    def count(self) -> int:
        return len(self.get_all())

    def get_total_population(self) -> int:
        return sum(row.population for row in self.get_all())
