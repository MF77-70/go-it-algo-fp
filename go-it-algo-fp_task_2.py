import turtle


def draw_pythagoras_tree(t, length, level, angle=45, shrink=0.7):
    """
    Рекурсивне малювання фрактала "дерево Піфагора".
    """
    if level == 0:
        return
    
    # малюємо стовбур вперед
    t.forward(length)

    # права гілка
    t.right(angle)
    draw_pythagoras_tree(t, length * shrink, level - 1, angle, shrink)

    # повертаємось і малюємо ліву гілку
    t.left(2 * angle)
    draw_pythagoras_tree(t, length * shrink, level - 1, angle, shrink)

    # повертаємо напрямок як був
    t.right(angle)

    # повертаємось назад до початку поточної гілки
    t.backward(length)


def main():
    # користувач задає рівень рекурсії
    try:
        level = int(input("Вкажіть рівень рекурсії (наприклад 8-12): ").strip())
    except ValueError:
        print("Помилка: потрібно ввести ціле число.")
        return

    if level < 0:
        print("Помилка: рівень рекурсії має бути >= 0.")
        return

    screen = turtle.Screen()
    screen.title("Фрактал: дерево Піфагора (рекурсія)")
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)          # максимально швидко
    t.pensize(2)

    # стартова позиція: внизу по центру, дивимось вгору
    t.penup()
    t.goto(0, -250)
    t.setheading(90)
    t.pendown()

    # параметри старту
    start_length = 120

    draw_pythagoras_tree(t, start_length, level)

    screen.mainloop()


if __name__ == "__main__":
    main()
