import os
import numpy as np
import matplotlib.pyplot as plt
from load_data import load_sales_data

def calc_revenue(row: dict) -> float:
    return row["unit_price"] * row["quantity"]

def get_total_and_mean_revenue(data: list[dict]) -> tuple[float, float]:
    revenues = [calc_revenue(row) for row in data]
    total = sum(revenues)
    mean = total / len(revenues) if revenues else 0.0
    return total, mean

def get_revenue_by_category(data: list[dict]) -> dict[str, float]:
    totals = {}
    for row in data:
        cat = row["category"]
        totals[cat] = totals.get(cat, 0.0) + calc_revenue(row)
    return totals

def get_revenue_by_month(data: list[dict]) -> dict[str, float]:
    sorted_data = sorted(data, key=lambda x: x["month_num"])
    totals = {}
    for row in sorted_data:
        month = row["month_name"]
        totals[month] = totals.get(month, 0.0) + calc_revenue(row)
    return totals

def get_revenue_by_city(data: list[dict]) -> dict[str, float]:
    totals = {}
    for row in data:
        city = row["city"]
        totals[city] = totals.get(city, 0.0) + calc_revenue(row)
    return totals

def run_numpy_analysis(data: list[dict]) -> None:
    revenues = np.array([calc_revenue(row) for row in data])
    print("\n--- NumPy: одномерный массив выручки ---")
    print("Форма массива values:", revenues.shape)
    print(f"Среднее: {revenues.mean():.2f}, Максимум: {revenues.max():.2f}")

    above_average = revenues[revenues > revenues.mean()]
    print("Чеков с выручкой выше среднего:", len(above_average))

    table = np.array([[row["unit_price"], row["quantity"]] for row in data])
    print("\n--- NumPy: таблица (цена, количество) ---")
    print("Форма таблицы table:", table.shape)
    print("Первые 3 строки и 2 столбца:\n", table[:3, :2])

def build_charts(data: list[dict], by_month: dict, by_cat: dict) -> None:
    os.makedirs("charts", exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(list(by_month.keys()), list(by_month.values()), marker="o", linewidth=2, color="#1f77b4")
    ax.set_title("Динамика выручки по месяцам (2019)")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка, $")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.savefig("charts/line_monthly.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    sorted_cats = sorted(by_cat.items(), key=lambda x: x[1], reverse=True)
    cats = [item[0] for item in sorted_cats]
    vals = [item[1] for item in sorted_cats]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(cats, vals, color="#2ca02c")
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по категориям товаров")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка, $")
    plt.xticks(rotation=20, ha="right")
    fig.savefig("charts/bar_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    prices = [row["unit_price"] for row in data]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(prices, bins=15, color="#ff7f0e", edgecolor="black")
    ax.set_title("Распределение цены за единицу товара")
    ax.set_xlabel("Цена товара, $")
    ax.set_ylabel("Количество продаж")
    fig.savefig("charts/hist_price.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    quantities = [row["quantity"] for row in data]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(prices, quantities, alpha=0.5, color="#9467bd")
    ax.set_title("Зависимость количества товаров от цены")
    ax.set_xlabel("Цена за единицу, $")
    ax.set_ylabel("Количество в чеке, шт.")
    fig.savefig("charts/scatter_price_qty.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def main() -> None:
    data = load_sales_data("data/source.csv")

    row_count = len(data)
    total_rev, mean_rev = get_total_and_mean_revenue(data)
    by_category = get_revenue_by_category(data)
    top_category = max(by_category.items(), key=lambda x: x[1])
    by_month = get_revenue_by_month(data)
    by_city = get_revenue_by_city(data)

    lines = [
        f"Строк в файле: {row_count}",
        f"Общая выручка (цена * количество): {total_rev:.2f} $",
        f"Средний чек (выручка на покупку): {mean_rev:.2f} $",
        f"Самая доходная категория: {top_category[0]} ({top_category[1]:.2f} $)",
        "Выручка по месяцам: " + ", ".join(f"{k}: {v:.2f} $" for k, v in by_month.items()),
        f"Сравнение городов — Naypyitaw: {by_city.get('Naypyitaw', 0):.2f} $ vs Yangon: {by_city.get('Yangon', 0):.2f} $",
    ]

    output_text = "\n".join(lines)
    print(output_text)

    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", mode="w", encoding="utf-8") as out_file:
        out_file.write(output_text + "\n")

    run_numpy_analysis(data)
    build_charts(data, by_month, by_category)
    print("\nГрафики успешно сохранены в папку charts/.")

if __name__ == "__main__":
    main()
