"""
Execution Path and CFG Tracer Module (src/tracer.py)
===================================================
Дисциплина: Тестирование программного обеспечения
Вариант 3: «Вычисление чисел Фибоначчи»
Студент: Баймуратов А.И., гр. БПИ-23-01
Преподаватель: к.х.н., доцент Махмутова Р.И.
УГНТУ, 2026

Модуль регистрации маршрутов исполнения в графе потока управления (CFG).
"""

from typing import Any, Iterator, List, Optional


class CFGTracer:
    """
    Класс для динамической регистрации последовательности пройденных узлов CFG.

    Методы:
      step(node_id): регистрирует посещение вершины node_id.
      get_path(): возвращает полный список посещенных вершин.
      get_unique_path(): убирает только последовательные дубликаты узла.
      format_route(sep): возвращает строковое представление маршрута.
      format_unique_route(sep): возвращает сжатое строковое представление маршрута.
      reset(): очищает историю посещенных вершин.
    """

    def __init__(self) -> None:
        self._path: List[str] = []

    def step(self, node_id: str) -> None:
        """
        Регистрирует посещение вершины графа.

        Параметры:
          node_id: строковый идентификатор вершины (например, '1', '2', '8').
        """
        node_str = str(node_id)
        # Идемпотентность терминального узла 11: исключает повторный ошибочный шаг
        if node_str == "11" and self._path and self._path[-1] == "11":
            return
        self._path.append(node_str)

    def get_path(self) -> List[str]:
        """
        Возвращает полную копию списка пройденных вершин.
        """
        return list(self._path)

    def get_unique_path(self) -> List[str]:
        """
        Возвращает последовательность вершин без последовательных дубликатов,
        не удаляя возвратов к вершинам при прохождении цикла.
        """
        if not self._path:
            return []
        compressed: List[str] = [self._path[0]]
        for node in self._path[1:]:
            if node != compressed[-1]:
                compressed.append(node)
        return compressed

    def format_route(self, separator: str = " -> ") -> str:
        """
        Форматирует полный маршрут в виде строки,
        например: '1 -> 11' при отклонении нецелого аргумента.
        """
        return separator.join(self._path)

    def format_unique_route(self, separator: str = " -> ") -> str:
        """
        Форматирует маршрут без последовательных дубликатов узла.
        """
        return separator.join(self.get_unique_path())

    def reset(self) -> None:
        """Сбрасывает накопленный маршрут."""
        self._path.clear()

    @property
    def is_terminated(self) -> bool:
        """Проверяет, завершился ли маршрут в терминальном стоковом узле (11)."""
        return len(self._path) > 0 and self._path[-1] == "11"

    @property
    def last_node(self) -> Optional[str]:
        """Возвращает идентификатор последней зарегистрированной вершины или None."""
        return self._path[-1] if self._path else None

    def __enter__(self) -> "CFGTracer":
        self.reset()
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> None:
        pass

    def __iter__(self) -> Iterator[str]:
        return iter(self._path)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, CFGTracer):
            return self._path == other._path
        if isinstance(other, list):
            return self._path == [str(x) for x in other]
        return False

    def __len__(self) -> int:
        return len(self._path)

    def __repr__(self) -> str:
        return f"CFGTracer(steps={len(self._path)}, route={self.format_route()!r})"
