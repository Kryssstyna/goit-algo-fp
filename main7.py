import random
from typing import Dict, Tuple

import matplotlib.pyplot as plt


# Аналітичні ймовірності сум для двох шестигранних кубиків.
# Кількість можливих комбінацій дорівнює 36.
ANALYTICAL_COUNTS = {
    2: 1,
    3: 2,
    4: 3,
    5: 4,
    6: 5,
    7: 6,
    8: 5,
    9: 4,
    10: 3,
    11: 2,
    12: 1
}


def monte_carlo_simulation(
    number_of_rolls: int
) -> Tuple[Dict[int, int], Dict[int, float]]:
    """
    Моделює кидання двох кубиків методом Монте-Карло.

    Повертає:
    - кількість появ кожної суми;
    - ймовірність появи кожної суми у відсотках.
    """
    sum_counts = {dice_sum: 0 for dice_sum in range(2, 13)}

    for _ in range(number_of_rolls):
        first_die = random.randint(1, 6)
        second_die = random.randint(1, 6)

        dice_sum = first_die + second_die
        sum_counts[dice_sum] += 1

    probabilities = {
        dice_sum: sum_counts[dice_sum] / number_of_rolls * 100
        for dice_sum in range(2, 13)
    }

    return sum_counts, probabilities


def calculate_analytical_probabilities() -> Dict[int, float]:
    """
    Обчислює аналітичні ймовірності сум двох кубиків
    у відсотках.
    """
    return {
        dice_sum: combinations / 36 * 100
        for dice_sum, combinations in ANALYTICAL_COUNTS.items()
    }


def print_results_table(
    number_of_rolls: int,
    sum_counts: Dict[int, int],
    monte_carlo_probabilities: Dict[int, float],
    analytical_probabilities: Dict[int, float]
) -> None:
    """Виводить таблицю результатів у консоль."""
    print("\nРЕЗУЛЬТАТИ МЕТОДУ МОНТЕ-КАРЛО")
    print(f"Кількість кидків: {number_of_rolls:,}".replace(",", " "))
    print("-" * 79)
    print(
        f"{'Сума':<8}"
        f"{'Кількість':<15}"
        f"{'Монте-Карло, %':<20}"
        f"{'Аналітична, %':<20}"
        f"{'Різниця, %':<15}"
    )
    print("-" * 79)

    for dice_sum in range(2, 13):
        monte_carlo_value = monte_carlo_probabilities[dice_sum]
        analytical_value = analytical_probabilities[dice_sum]
        difference = abs(monte_carlo_value - analytical_value)

        print(
            f"{dice_sum:<8}"
            f"{sum_counts[dice_sum]:<15}"
            f"{monte_carlo_value:<20.2f}"
            f"{analytical_value:<20.2f}"
            f"{difference:<15.2f}"
        )

    print("-" * 79)


def draw_probability_chart(
    monte_carlo_probabilities: Dict[int, float],
    analytical_probabilities: Dict[int, float]
) -> None:
    """
    Будує графік порівняння ймовірностей:
    результатів Монте-Карло та аналітичних розрахунків.
    """
    sums = list(range(2, 13))

    monte_carlo_values = [
        monte_carlo_probabilities[dice_sum]
        for dice_sum in sums
    ]

    analytical_values = [
        analytical_probabilities[dice_sum]
        for dice_sum in sums
    ]

    bar_width = 0.38
    left_positions = [dice_sum - bar_width / 2 for dice_sum in sums]
    right_positions = [dice_sum + bar_width / 2 for dice_sum in sums]

    plt.figure(figsize=(12, 7))

    plt.bar(
        left_positions,
        monte_carlo_values,
        width=bar_width,
        label="Метод Монте-Карло",
        color="#1296F0"
    )

    plt.bar(
        right_positions,
        analytical_values,
        width=bar_width,
        label="Аналітичні значення",
        color="#F39C12"
    )

    plt.title(
        "Ймовірності сум при киданні двох кубиків",
        fontsize=14
    )
    plt.xlabel("Сума чисел на кубиках", fontsize=12)
    plt.ylabel("Ймовірність, %", fontsize=12)
    plt.xticks(sums)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()

    chart_filename = "monte_carlo_probabilities.png"
    plt.savefig(chart_filename, dpi=300)

    print(f"\nГрафік збережено у файл: {chart_filename}")

    plt.show()


def get_number_of_rolls() -> int:
    """Отримує від користувача кількість кидків."""
    while True:
        try:
            number_of_rolls = int(
                input(
                    "Введіть кількість кидків кубиків "
                    "(наприклад, 100000): "
                )
            )

            if number_of_rolls <= 0:
                print("Помилка: кількість кидків має бути більшою за нуль.")
                continue

            return number_of_rolls

        except ValueError:
            print("Помилка: необхідно ввести ціле число.")


def main() -> None:
    """Головна функція програми."""
    print("МЕТОД МОНТЕ-КАРЛО: КИДАННЯ ДВОХ КУБИКІВ")
    print("=" * 55)

    number_of_rolls = get_number_of_rolls()

    sum_counts, monte_carlo_probabilities = monte_carlo_simulation(
        number_of_rolls
    )

    analytical_probabilities = calculate_analytical_probabilities()

    print_results_table(
        number_of_rolls,
        sum_counts,
        monte_carlo_probabilities,
        analytical_probabilities
    )

    draw_probability_chart(
        monte_carlo_probabilities,
        analytical_probabilities
    )


if __name__ == "__main__":
    main()