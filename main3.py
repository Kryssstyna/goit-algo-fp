import heapq
from math import inf
from typing import Optional


class Graph:
    """Зважений неорієнтований граф на основі списку суміжності."""

    def __init__(self) -> None:
        self.adjacency_list: dict[str, list[tuple[str, int]]] = {}

    def add_vertex(self, vertex: str) -> None:
        """Додавання вершини до графа."""
        if vertex not in self.adjacency_list:
            self.adjacency_list[vertex] = []

    def add_edge(self, first: str, second: str, weight: int) -> None:
        """
        Додавання ребра між двома вершинами.

        Граф є неорієнтованим, тому ребро додається
        в обох напрямках.
        """
        if weight < 0:
            raise ValueError(
                "Алгоритм Дейкстри не працює з від'ємними вагами."
            )

        self.add_vertex(first)
        self.add_vertex(second)

        self.adjacency_list[first].append((second, weight))
        self.adjacency_list[second].append((first, weight))

    def print_graph(self) -> None:
        """Виведення створеного графа на екран."""
        print("Граф у вигляді списку суміжності:")

        for vertex, edges in self.adjacency_list.items():
            neighbors = ", ".join(
                f"{neighbor}({weight})" for neighbor, weight in edges
            )
            print(f"{vertex}: {neighbors}")

    def dijkstra(
        self,
        start_vertex: str
    ) -> tuple[dict[str, float], dict[str, Optional[str]]]:
        """
        Алгоритм Дейкстри для пошуку найкоротших шляхів
        від початкової вершини до всіх інших.

        Для оптимізації вибору вершини з найменшою
        відстанню використовується бінарна купа heapq.
        """
        if start_vertex not in self.adjacency_list:
            raise ValueError(
                f"Вершина {start_vertex} відсутня у графі."
            )

        # Початкові відстані до всіх вершин дорівнюють нескінченності.
        distances: dict[str, float] = {
            vertex: inf for vertex in self.adjacency_list
        }

        # Словник для відновлення найкоротших маршрутів.
        previous_vertices: dict[str, Optional[str]] = {
            vertex: None for vertex in self.adjacency_list
        }

        # Відстань від стартової вершини до самої себе дорівнює 0.
        distances[start_vertex] = 0

        # Бінарна купа зберігає пари:
        # (поточна найкоротша відстань, вершина).
        binary_heap: list[tuple[float, str]] = [(0, start_vertex)]

        while binary_heap:
            current_distance, current_vertex = heapq.heappop(binary_heap)

            # Якщо в купі залишився застарілий запис,
            # його не потрібно обробляти.
            if current_distance > distances[current_vertex]:
                continue

            # Перегляд усіх сусідніх вершин.
            for neighbor, weight in self.adjacency_list[current_vertex]:
                new_distance = current_distance + weight

                # Якщо знайдено коротший шлях, оновлюємо дані.
                if new_distance < distances[neighbor]:
                    distances[neighbor] = new_distance
                    previous_vertices[neighbor] = current_vertex

                    heapq.heappush(
                        binary_heap,
                        (new_distance, neighbor)
                    )

        return distances, previous_vertices

    @staticmethod
    def reconstruct_path(
        previous_vertices: dict[str, Optional[str]],
        start_vertex: str,
        finish_vertex: str
    ) -> list[str]:
        """Відновлення найкоротшого шляху між двома вершинами."""
        path: list[str] = []
        current_vertex: Optional[str] = finish_vertex

        while current_vertex is not None:
            path.append(current_vertex)
            current_vertex = previous_vertices[current_vertex]

        path.reverse()

        if not path or path[0] != start_vertex:
            return []

        return path


def create_graph() -> Graph:
    """Створення зваженого графа для демонстрації роботи алгоритму."""
    graph = Graph()

    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("B", "C", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 8)
    graph.add_edge("C", "E", 10)
    graph.add_edge("D", "E", 2)
    graph.add_edge("D", "F", 6)
    graph.add_edge("E", "F", 3)

    return graph


def main() -> None:
    """Головна функція програми."""
    graph = create_graph()

    graph.print_graph()

    print("\nДоступні вершини: A, B, C, D, E, F")
    start_vertex = input("Введіть початкову вершину: ").strip().upper()

    try:
        distances, previous_vertices = graph.dijkstra(start_vertex)
    except ValueError as error:
        print(f"\nПомилка: {error}")
        return

    print(f"\nНайкоротші шляхи від вершини {start_vertex}:")
    print("-" * 55)
    print(f"{'Вершина':<12}{'Відстань':<14}{'Найкоротший шлях'}")
    print("-" * 55)

    for vertex in sorted(graph.adjacency_list):
        distance = distances[vertex]

        if distance == inf:
            print(f"{vertex:<12}{'∞':<14}Шлях відсутній")
        else:
            path = graph.reconstruct_path(
                previous_vertices,
                start_vertex,
                vertex
            )
            path_string = " -> ".join(path)

            print(f"{vertex:<12}{int(distance):<14}{path_string}")


if __name__ == "__main__":
    main()