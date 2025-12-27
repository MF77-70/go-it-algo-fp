from typing import Dict, List, Tuple


items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350}
}


def greedy_algorithm(items: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    """
    Жадібний алгоритм: сортуємо за calories/cost (спадання),
    беремо страви поки не вичерпано бюджет.
    Повертає список назв страв.
    """
    ranked = []
    for name, data in items.items():
        cost = data["cost"]
        calories = data["calories"]
        ratio = calories / cost
        ranked.append((ratio, name))

    ranked.sort(reverse=True)  # від більшого ratio до меншого

    chosen: List[str] = []
    spent = 0

    for _, name in ranked:
        cost = items[name]["cost"]
        if spent + cost <= budget:
            chosen.append(name)
            spent += cost

    return chosen


def dynamic_programming(items: Dict[str, Dict[str, int]], budget: int) -> List[str]:
    """
    Динамічне програмування (0/1 рюкзак):
    dp[b] = максимальні калорії при бюджеті b
    Відновлюємо набір страв через таблицю "take".
    Повертає оптимальний список назв страв.
    """
    names = list(items.keys())
    n = len(names)

    # dp[i][b] = max calories using first i items with budget b
    dp = [[0] * (budget + 1) for _ in range(n + 1)]
    take = [[False] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = names[i - 1]
        cost = items[name]["cost"]
        cal = items[name]["calories"]

        for b in range(budget + 1):
            # варіант 1: не беремо item i
            best = dp[i - 1][b]

            # варіант 2: беремо item i (якщо влазить)
            if cost <= b:
                candidate = dp[i - 1][b - cost] + cal
                if candidate > best:
                    best = candidate
                    take[i][b] = True

            dp[i][b] = best

    # відновлюємо вибір
    chosen: List[str] = []
    b = budget
    for i in range(n, 0, -1):
        if take[i][b]:
            name = names[i - 1]
            chosen.append(name)
            b -= items[name]["cost"]

    chosen.reverse()
    return chosen


def total_cost_and_calories(items: Dict[str, Dict[str, int]], chosen: List[str]) -> Tuple[int, int]:
    cost_sum = sum(items[name]["cost"] for name in chosen)
    cal_sum = sum(items[name]["calories"] for name in chosen)
    return cost_sum, cal_sum


def main() -> None:
    try:
        budget = int(input("Вкажіть бюджет (наприклад 100): ").strip())
    except ValueError:
        print("Помилка: введіть ціле число.")
        return

    if budget < 0:
        print("Помилка: бюджет має бути >= 0.")
        return

    greedy_choice = greedy_algorithm(items, budget)
    dp_choice = dynamic_programming(items, budget)

    g_cost, g_cal = total_cost_and_calories(items, greedy_choice)
    d_cost, d_cal = total_cost_and_calories(items, dp_choice)

    print("\n=== Жадібний алгоритм ===")
    print("Вибрані страви:", greedy_choice)
    print(f"Сума вартості: {g_cost} / бюджет {budget}")
    print(f"Сума калорій:  {g_cal}")

    print("\n=== Динамічне програмування (оптимально) ===")
    print("Вибрані страви:", dp_choice)
    print(f"Сума вартості: {d_cost} / бюджет {budget}")
    print(f"Сума калорій:  {d_cal}")


if __name__ == "__main__":
    main()
