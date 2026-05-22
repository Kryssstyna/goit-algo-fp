from typing import Dict, List, Tuple


# Дані про страви:
# cost — вартість страви;
# calories — кількість калорій.
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


def greedy_algorithm(
    food_items: Dict[str, Dict[str, int]],
    budget: int
) -> Tuple[List[str], int, int]:
    """
    Жадібний алгоритм.

    Страви сортуються за співвідношенням:
    calories / cost.

    Алгоритм послідовно додає страви з найбільшим
    співвідношенням калорій до вартості, якщо бюджет
    дозволяє їх придбати.
    """
    sorted_items = sorted(
        food_items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True
    )

    selected_items: List[str] = []
    total_cost = 0
    total_calories = 0

    for name, information in sorted_items:
        cost = information["cost"]
        calories = information["calories"]

        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories

    return selected_items, total_cost, total_calories


def dynamic_programming(
    food_items: Dict[str, Dict[str, int]],
    budget: int
) -> Tuple[List[str], int, int]:
    """
    Алгоритм динамічного програмування.

    Реалізує задачу рюкзака 0/1:
    кожну страву можна вибрати не більше одного разу.

    dp[i][current_budget] зберігає максимальну кількість
    калорій, яку можна отримати, використовуючи перші i страв
    у межах поточного бюджету.
    """
    item_names = list(food_items.keys())
    item_count = len(item_names)

    dp = [
        [0 for _ in range(budget + 1)]
        for _ in range(item_count + 1)
    ]

    for i in range(1, item_count + 1):
        item_name = item_names[i - 1]
        item_cost = food_items[item_name]["cost"]
        item_calories = food_items[item_name]["calories"]

        for current_budget in range(budget + 1):
            if item_cost <= current_budget:
                without_item = dp[i - 1][current_budget]
                with_item = (
                    dp[i - 1][current_budget - item_cost]
                    + item_calories
                )

                dp[i][current_budget] = max(without_item, with_item)
            else:
                dp[i][current_budget] = dp[i - 1][current_budget]

    selected_items: List[str] = []
    remaining_budget = budget

    # Відновлення набору вибраних страв.
    for i in range(item_count, 0, -1):
        if dp[i][remaining_budget] != dp[i - 1][remaining_budget]:
            item_name = item_names[i - 1]
            selected_items.append(item_name)
            remaining_budget -= food_items[item_name]["cost"]

    selected_items.reverse()

    total_cost = sum(
        food_items[item_name]["cost"]
        for item_name in selected_items
    )

    total_calories = sum(
        food_items[item_name]["calories"]
        for item_name in selected_items
    )

    return selected_items, total_cost, total_calories


def print_available_items(food_items: Dict[str, Dict[str, int]]) -> None:
    """Виводить список доступних страв."""
    print("\nДоступні страви:")
    print("-" * 52)
    print(f"{'Страва':<15}{'Вартість':<15}{'Калорійність':<15}")
    print("-" * 52)

    for name, information in food_items.items():
        print(
            f"{name:<15}"
            f"{information['cost']:<15}"
            f"{information['calories']:<15}"
        )

    print("-" * 52)


def print_result(
    algorithm_name: str,
    selected_items: List[str],
    total_cost: int,
    total_calories: int,
    budget: int
) -> None:
    """Виводить результат роботи алгоритму."""
    print(f"\n{algorithm_name}")
    print("-" * 52)

    if selected_items:
        print("Обрані страви:", ", ".join(selected_items))
    else:
        print("Обрані страви: немає")

    print(f"Загальна вартість: {total_cost}")
    print(f"Загальна калорійність: {total_calories}")
    print(f"Залишок бюджету: {budget - total_cost}")


def get_budget() -> int:
    """Отримує коректний бюджет від користувача."""
    while True:
        try:
            budget = int(input("\nВведіть доступний бюджет: "))

            if budget < 0:
                print("Помилка: бюджет не може бути від'ємним.")
                continue

            return budget

        except ValueError:
            print("Помилка: потрібно ввести ціле число.")


def main() -> None:
    """Головна функція програми."""
    print("ВИБІР ЇЖІ В МЕЖАХ БЮДЖЕТУ")
    print("Жадібний алгоритм та динамічне програмування")
    print("=" * 52)

    print_available_items(items)

    budget = get_budget()

    greedy_items, greedy_cost, greedy_calories = greedy_algorithm(
        items,
        budget
    )

    dynamic_items, dynamic_cost, dynamic_calories = dynamic_programming(
        items,
        budget
    )

    print_result(
        "Результат жадібного алгоритму:",
        greedy_items,
        greedy_cost,
        greedy_calories,
        budget
    )

    print_result(
        "Результат динамічного програмування:",
        dynamic_items,
        dynamic_cost,
        dynamic_calories,
        budget
    )

    print("\nПорівняння алгоритмів:")
    print("-" * 52)

    difference = dynamic_calories - greedy_calories

    if difference > 0:
        print(
            "Динамічне програмування знайшло кращий результат "
            f"на {difference} калорій."
        )
    elif difference == 0:
        print("Обидва алгоритми отримали однакову калорійність.")
    else:
        print("Жадібний алгоритм отримав більшу калорійність.")


if __name__ == "__main__":
    main()