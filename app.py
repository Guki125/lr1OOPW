from flask import Flask, render_template

app = Flask(__name__)

items = [
    {"name": "atlas", "category": "books", "price": 650, "qty": 1},
    {"name": "journal", "category": "books", "price": 240, "qty": 2},
    {"name": "calculator", "category": "electronics", "price": 570, "qty": 1},
    {"name": "folder", "category": "stationery", "price": 70, "qty": 5},
    {"name": "cup", "category": "home", "price": 120, "qty": 4}
]
P = 600

def capitalize(name):
    return name[0].upper() + name[1:]

def apply_discount(items, percent=10):
    k = 1 - percent / 100
    return [
        {**item, "price": round(item["price"] * k)}
        for item in items
    ]

@app.route("/")
def index():
    # 1. Сумарна кількість
    total_qty = sum(item["qty"] for item in items)
    # 2. Загальна вартість
    total_cost = sum(item["price"] * item["qty"] for item in items)
    # 3. Назви з великої
    cap_names = [capitalize(item["name"]) for item in items]
    # 4. Товари дорожчі за P
    expensive = [item for item in items if item["price"] > P]
    # 5. Відсортовано
    sorted_items = sorted(items, key=lambda x: x["price"])
    # 6. Агрегація по категоріях
    category_totals = {}
    for item in items:
        category_totals[item["category"]] = category_totals.get(item["category"], 0) + item["price"] * item["qty"]
    # 7. Знижка
    discounted = apply_discount(items, 10)
    return render_template(
        "index.html",
        items=items,
        total_qty=total_qty,
        total_cost=total_cost,
        cap_names=cap_names,
        expensive=expensive,
        sorted_items=sorted_items,
        category_totals=category_totals,
        discounted=discounted
    )

if __name__ == "__main__":
    app.run(debug=True)