import math
import turtle


def draw_pythagoras_tree(
    pen: turtle.Turtle,
    branch_length: float,
    recursion_level: int
) -> None:
    """
    Рекурсивно малює фрактал "дерево Піфагора".

    pen             - об'єкт turtle для малювання;
    branch_length   - довжина поточної гілки;
    recursion_level - поточний рівень рекурсії.
    """

    # Базовий випадок: якщо рівень рекурсії дорівнює нулю,
    # подальше малювання припиняється.
    if recursion_level == 0:
        return

    # Малюємо поточну гілку.
    pen.forward(branch_length)

    # Довжина наступних гілок зменшується.
    new_length = branch_length * math.sqrt(2) / 2

    # Малюємо ліву гілку.
    pen.left(45)
    draw_pythagoras_tree(pen, new_length, recursion_level - 1)

    # Малюємо праву гілку.
    pen.right(90)
    draw_pythagoras_tree(pen, new_length, recursion_level - 1)

    # Повертаємо напрямок і позицію turtle у початковий стан.
    pen.left(45)
    pen.backward(branch_length)


def get_recursion_level() -> int:
    """Отримує від користувача коректний рівень рекурсії."""

    while True:
        try:
            level = int(input("Вкажіть рівень рекурсії від 1 до 12: "))

            if 1 <= level <= 12:
                return level

            print("Помилка: введіть число від 1 до 12.")

        except ValueError:
            print("Помилка: необхідно ввести ціле число.")


def main() -> None:
    """Головна функція програми."""

    # Користувач вводить бажаний рівень рекурсії.
    recursion_level = get_recursion_level()

    # Налаштування вікна.
    screen = turtle.Screen()
    screen.setup(width=1000, height=850)
    screen.bgcolor("white")
    screen.title(f"Дерево Піфагора. Рівень рекурсії: {recursion_level}")

    # Вимикаємо покрокову анімацію для швидкого малювання.
    screen.tracer(0)

    # Створення об'єкта turtle.
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.color("#b63a3a")
    pen.pensize(2)

    # Встановлюємо початкову позицію для малювання дерева.
    pen.penup()
    pen.goto(0, -330)
    pen.setheading(90)
    pen.pendown()

    # Початкова довжина стовбура.
    start_length = 180

    # Побудова дерева Піфагора.
    draw_pythagoras_tree(pen, start_length, recursion_level)

    # Відображення результату.
    screen.update()

    # Вікно закриється після натискання мишкою.
    screen.exitonclick()


if __name__ == "__main__":
    main()