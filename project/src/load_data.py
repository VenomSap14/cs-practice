import csv
from datetime import datetime

MONTH_NAMES = {
    1: "Январь", 2: "Февраль", 3: "Март", 4: "Апрель",
    5: "Май", 6: "Июнь", 7: "Июль", 8: "Август",
    9: "Сентябрь", 10: "Октябрь", 11: "Ноябрь", 12: "Декабрь",
}

def load_sales_data(filepath: str) -> list[dict]:
    records = []
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            date_obj = datetime.strptime(row["Date"].strip(), "%m/%d/%Y")
            records.append({
                "invoice_id": row["Invoice ID"].strip(),
                "city": row["City"].strip(),
                "category": row["Product line"].strip(),
                "unit_price": float(row["Unit price"]),
                "quantity": int(row["Quantity"]),
                "rating": float(row["Rating"]),
                "date": date_obj,
                "month_num": date_obj.month,
                "month_name": MONTH_NAMES[date_obj.month],
            })
    return records
