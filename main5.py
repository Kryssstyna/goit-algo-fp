import uuid
import heapq
from collections import deque
from typing import Dict, List, Optional, Tuple

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    """Вузол бінарного дерева."""

    def __init__(self, key: int, color: str = "#0B3D91") -> None:
        self.left: Optional["Node"] = None
        self.right: Optional["Node"] = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def heap_to_tree(heap: List[int]) -> Optional[Node]:
    """
    Створює бінарне дерево з масиву бінарної купи.

    Для елемента з індексом i:
    - лівий нащадок: 2 * i + 1;
    - правий нащадок: 2 * i + 2.

    Рекурсія не використовується.
    """
    if not heap:
        return None

    nodes = [Node(value) for value in heap]

    for index, node in enumerate(nodes):
        left_index = 2 * index + 1
        right_index = 2 * index + 2

        if left_index < len(nodes):
            node.left = nodes[left_index]

        if right_index < len(nodes):
            node.right = nodes[right_index]

    return nodes[0]


def build_graph(
    root: Optional[Node]
) -> Tuple[nx.DiGraph, Dict[str, Tuple[float, float]]]:
    """
    Створює граф NetworkX і координати вузлів для відображення.
    Для обходу дерева використовується черга, рекурсія не застосовується.
    """
    graph = nx.DiGraph()
    positions: Dict[str, Tuple[float, float]] = {}

    if root is None:
        return graph, positions

    queue = deque([(root, 0.0, 0.0, 1)])

    while queue:
        node, x, y, layer = queue.popleft()

        graph.add_node(node.id, label=node.val)
        positions[node.id] = (x, y)

        offset = 1 / (2 ** layer)

        if node.left is not None:
            graph.add_edge(node.id, node.left.id)
            queue.append((node.left, x - offset, y - 1, layer + 1))

        if node.right is not None:
            graph.add_edge(node.id, node.right.id)
            queue.append((node.right, x + offset, y - 1, layer + 1))

    return graph, positions


def dfs_iterative(root: Optional[Node]) -> List[Node]:
    """
    Обхід дерева в глибину DFS.

    Використовується стек.
    Порядок обходу: корінь -> ліве піддерево -> праве піддерево.
    """
    if root is None:
        return []

    traversal_order: List[Node] = []
    stack: List[Node] = [root]

    while stack:
        current_node = stack.pop()
        traversal_order.append(current_node)

        # Правий вузол додається першим,
        # щоб лівий був оброблений раніше.
        if current_node.right is not None:
            stack.append(current_node.right)

        if current_node.left is not None:
            stack.append(current_node.left)

    return traversal_order


def bfs_iterative(root: Optional[Node]) -> List[Node]:
    """
    Обхід дерева в ширину BFS.

    Використовується черга.
    Вузли відвідуються рівень за рівнем.
    """
    if root is None:
        return []

    traversal_order: List[Node] = []
    queue = deque([root])

    while queue:
        current_node = queue.popleft()
        traversal_order.append(current_node)

        if current_node.left is not None:
            queue.append(current_node.left)

        if current_node.right is not None:
            queue.append(current_node.right)

    return traversal_order


def generate_gradient_colors(count: int) -> List[str]:
    """
    Генерує унікальні кольори у форматі HEX RGB.

    Перший відвіданий вузол має темно-синій колір,
    останній — світло-блакитний.
    """
    if count == 0:
        return []

    start_color = (11, 61, 145)       # #0B3D91
    end_color = (189, 231, 255)       # #BDE7FF

    if count == 1:
        return ["#{:02X}{:02X}{:02X}".format(*start_color)]

    colors: List[str] = []

    for index in range(count):
        coefficient = index / (count - 1)

        red = round(
            start_color[0]
            + (end_color[0] - start_color[0]) * coefficient
        )
        green = round(
            start_color[1]
            + (end_color[1] - start_color[1]) * coefficient
        )
        blue = round(
            start_color[2]
            + (end_color[2] - start_color[2]) * coefficient
        )

        colors.append(f"#{red:02X}{green:02X}{blue:02X}")

    return colors


def draw_traversal(
    root: Node,
    traversal_order: List[Node],
    title: str
) -> None:
    """
    Візуалізує дерево відповідно до заданого порядку обходу.

    У кожному вузлі:
    - верхній рядок — значення елемента;
    - нижній рядок — номер кроку обходу.
    """
    graph, positions = build_graph(root)

    colors = generate_gradient_colors(len(traversal_order))

    color_by_id = {
        node.id: colors[index]
        for index, node in enumerate(traversal_order)
    }

    step_by_id = {
        node.id: index + 1
        for index, node in enumerate(traversal_order)
    }

    labels = {
        node_id: f"{node_data['label']}\n#{step_by_id[node_id]}"
        for node_id, node_data in graph.nodes(data=True)
    }

    node_colors = [
        color_by_id[node_id]
        for node_id in graph.nodes()
    ]

    traversal_text = " -> ".join(
        str(node.val) for node in traversal_order
    )

    plt.figure(figsize=(12, 7))

    nx.draw(
        graph,
        pos=positions,
        labels=labels,
        arrows=False,
        node_size=2700,
        node_color=node_colors,
        edge_color="#59636E",
        linewidths=1.5,
        font_size=10,
        font_weight="bold"
    )

    plt.title(
        f"{title}\nПорядок обходу: {traversal_text}",
        fontsize=13
    )

    plt.subplots_adjust(top=0.84)


def get_numbers() -> List[int]:
    """Отримує від користувача числа для створення бінарної купи."""
    while True:
        user_input = input(
            "Введіть цілі числа через пробіл для створення купи: "
        )

        try:
            numbers = [int(item) for item in user_input.split()]

            if not numbers:
                print("Помилка: потрібно ввести хоча б одне число.")
                continue

            return numbers

        except ValueError:
            print("Помилка: вводити можна лише цілі числа через пробіл.")


def main() -> None:
    """Головна функція програми."""
    print("ВІЗУАЛІЗАЦІЯ ОБХОДУ БІНАРНОГО ДЕРЕВА")
    print("=" * 52)

    numbers = get_numbers()

    # Перетворення введених чисел у мінімальну бінарну купу.
    heapq.heapify(numbers)

    print("\nМінімальна бінарна купа у вигляді масиву:")
    print(numbers)

    # Створення дерева з масиву купи.
    root = heap_to_tree(numbers)

    if root is None:
        print("Купа порожня. Візуалізація неможлива.")
        return

    # Обхід у глибину за допомогою стека.
    dfs_order = dfs_iterative(root)

    # Обхід у ширину за допомогою черги.
    bfs_order = bfs_iterative(root)

    print("\nDFS — обхід у глибину:")
    print(" -> ".join(str(node.val) for node in dfs_order))

    print("\nBFS — обхід у ширину:")
    print(" -> ".join(str(node.val) for node in bfs_order))

    # Побудова двох візуалізацій.
    draw_traversal(
        root,
        dfs_order,
        "DFS — обхід у глибину з використанням стека"
    )

    draw_traversal(
        root,
        bfs_order,
        "BFS — обхід у ширину з використанням черги"
    )

    # Показ вікон з графіками.
    plt.show()


if __name__ == "__main__":
    main()