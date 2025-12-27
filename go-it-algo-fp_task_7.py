import random
from collections import Counter
import matplotlib.pyplot as plt


def simulate_dice_rolls(n_rolls: int, seed: int | None = 42) -> dict[int, float]:
    """
    Монте-Карло: кидаємо 2 кубики n_rolls разів і рахуємо ймовірності сум 2..12.
    Повертає {sum: probability}.
    """
    if seed is not None:
        random.seed(seed)

    counts = Counter()

    for _ in range(n_rolls):
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)
        s = d1 + d2
        counts[s] += 1

    probs = {s: counts[s] / n_rolls for s in range(2, 13)}
    return probs


def analytical_probabilities() -> dict[int, float]:
    """
    Аналітичні ймовірності для сум 2..12 (2 кубики):
    кількість комбінацій з 36.
    """
    combos = {
        2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6,
        8: 5, 9: 4, 10: 3, 11: 2, 12: 1
    }
    return {s: combos[s] / 36 for s in range(2, 13)}


def print_comparison_table(mc: dict[int, float], an: dict[int, float]) -> None:
    print("\n=== Порівняння: Монте-Карло vs Аналітика ===\n")
    print(f"{'Сума':>4} | {'MC ймовірність':>14} | {'Аналітика':>10} | {'Абс.різниця':>12}")
    print("-" * 52)

    for s in range(2, 13):
        diff = abs(mc[s] - an[s])
        print(f"{s:>4} | {mc[s]:>14.5f} | {an[s]:>10.5f} | {diff:>12.5f}")


def max_abs_difference(mc: dict[int, float], an: dict[int, float]) -> tuple[int, float]:
    best_sum = 2
    best_diff = abs(mc[2] - an[2])
    for s in range(3, 13):
        d = abs(mc[s] - an[s])
        if d > best_diff:
            best_diff = d
            best_sum = s
    return best_sum, best_diff


def plot_probabilities(mc: dict[int, float], an: dict[int, float]) -> None:
    sums = list(range(2, 13))
    mc_vals = [mc[s] for s in sums]
    an_vals = [an[s] for s in sums]

    x = list(range(len(sums)))
    width = 0.4

    plt.figure(figsize=(10, 5))
    plt.bar([i - width/2 for i in x], mc_vals, width=width, label="Monte-Carlo")
    plt.bar([i + width/2 for i in x], an_vals, width=width, label="Аналітика")
    plt.xticks(x, sums)
    plt.xlabel("Сума двох кубиків")
    plt.ylabel("Ймовірність")
    plt.title("Ймовірності сум (2 кубики): Монте-Карло vs Аналітика")
    plt.legend()
    plt.tight_layout()
    plt.show()


def main() -> None:
    N = 100_000  # кількість симуляцій (можна змінити)

    mc = simulate_dice_rolls(n_rolls=N, seed=42)
    an = analytical_probabilities()

    print(f"Кількість симуляцій: {N}")
    print_comparison_table(mc, an)

    # метрики відхилення
    diffs = [abs(mc[s] - an[s]) for s in range(2, 13)]
    avg_diff = sum(diffs) / len(diffs)
    s_max, d_max = max_abs_difference(mc, an)

    print("\n=== Висновок ===")
    print(f"Середнє відхилення (avg |MC - аналітика|): {avg_diff:.5f}")
    print(f"Найбільше відхилення: сума {s_max}, |MC - аналітика| = {d_max:.5f}")
    print("Чим більше симуляцій, тим ближче оцінки Монте-Карло до аналітичних значень.")

    plot_probabilities(mc, an)


if __name__ == "__main__":
    main()
