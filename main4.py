import uuid
import heapq

import networkx as nx
import matplotlib.pyplot as plt


class Node:
    """Клас вузла бінарного дерева."""

    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """
    Рекурсивно додає вузли та ребра дерева до графа NetworkX.

    graph - граф NetworkX;
    node  - поточний вузол дерева;
    pos   - координати вузлів для візуалізації;
    x, y  - координати поточного вузла;
    layer - рівень дерева.
    """
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left is not None:
            graph.add_edge(node.id, node.left.id)

            left_x = x - 1 / 2 ** layer
            pos[node.left.id] = (left_x, y - 1)

            add_edges(
                graph,
                node.left,
                pos,
                x=left_x,
                y=y - 1,
                layer=layer + 1
            )

        if node.right is not None:
            graph.add_edge(node.id, node.right.id)

            right_x = x + 1 / 2 ** layer
            pos[node.right.id] = (right_x, y - 1)

            add_edges(
                graph,
                node.right,
                pos,
                x=right_x,
                y=y - 1,
                layer=layer + 1
            )

    return graph


def heap_to_tree(heap, index=0):
    """
    Створює бінарне дерево з масиву бінарної купи.

    Для елемента з індексом i:
    - лівий нащадок має індекс 2 * i + 1;
    - правий нащадок має індекс 2 * i + 2.
    """
    if index >= len(heap):
        return None

    node = Node(heap[index])

    left_index = 2 * index + 1
    right_index = 2 * index + 2

    node.left = heap_to_tree(heap, left_index)
    node.right = heap_to_tree(heap, right_index)

    return node


def draw_tree(tree_root, heap):
    """Візуалізує дерево, створене з бінарної купи."""
    if tree_root is None:
        print("Купа порожня. Немає елементів для візуалізації.")
        return

    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}

    add_edges(tree, tree_root, pos)

    colors = [
        node_data["color"]
        for _, node_data in tree.nodes(data=True)
    ]

    labels = {
        node_id: node_data["label"]
        for node_id, node_data in tree.nodes(data=True)
    }

    plt.figure(figsize=(11, 7))

    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
        edge_color="gray",
        linewidths=1.5,
        font_size=12,
        font_weight="bold"
    )

    plt.title(
        f"Візуалізація мінімальної бінарної купи\nМасив купи: {heap}",
        fontsize=14
    )

    plt.show()


def visualize_heap(values):
    """
    Перетворює список чисел у мінімальну бінарну купу
    та виконує її візуалізацію.
    """
    heap = values.copy()

    # Створення мінімальної бінарної купи.
    heapq.heapify(heap)

    print("\nМінімальна бінарна купа у вигляді масиву:")
    print(heap)

    # Створення дерева з отриманої купи.
    tree_root = heap_to_tree(heap)

    # Візуалізація дерева.
    draw_tree(tree_root, heap)


def get_numbers():
    """Отримує від користувача числа для побудови купи."""
    while True:
        user_input = input(
            "Введіть цілі числа через пробіл для побудови купи: "
        )

        try:
            numbers = [int(number) for number in user_input.split()]

            if not numbers:
                print("Помилка: необхідно ввести хоча б одне число.")
                continue

            return numbers

        except ValueError:
            print("Помилка: вводити можна лише цілі числа.")


def main():
    """Головна функція програми."""
    print("ВІЗУАЛІЗАЦІЯ БІНАРНОЇ КУПИ")
    print("-" * 40)

    numbers = get_numbers()

    print("\nВведені елементи:")
    print(numbers)

    visualize_heap(numbers)


if __name__ == "__main__":
    main()