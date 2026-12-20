import json
from pathlib import Path


raw_orders = [
    {"order_id": "ORD-101", "customer": "  rahul sharma ", "amount": "1499.50", "status": "PAID"},
    {"order_id": "ORD-102", "customer": "ananya", "amount": None, "status": "PENDING"},
    {"order_id": "ORD-103", "customer": "Vikram", "amount": "-200", "status": "PAID"},
    {"order_id": "ORD-104", "customer": "priya ", "amount": "invalid_num", "status": "PAID"},
    {"order_id": "ORD-105", "status": "PAID", "amount": "850"},  # missing 'customer' key!
    {"order_id": "ORD-106", "customer": "karthik", "amount": "3200", "status": "CANCELLED"},
]

clean_data = []
def clean_order(record: dict) -> dict | None:
    if record.get("status") != "PAID":
        return None

    try:
        amount = float(record.get("amount"))
    except (ValueError, TypeError):
        return None

    if amount <= 0:
        return None

    customer = (record.get("customer") or "Unknown").strip().title()

    return {
        "order_id": record.get("order_id"),
        "customer": customer,
        "amount": amount,
    }


valid_orders = []
for order in raw_orders:
    cleaned = clean_order(order)
    if cleaned is not None:
        valid_orders.append(cleaned)

print(valid_orders)

total_revenue = sum(order["amount"] for order in valid_orders)
print(f"Valid Orders: {len(valid_orders)}")

print(f"Processed {len(raw_orders)} raw orders -> {len(valid_orders)} valid, {len(raw_orders) - len(valid_orders)} rejected")
print(f"Total Revenue: ₹{total_revenue:,.2f}")
print("Saved cleaned data to data/cleaned_orders.json")

output_dir = Path("data")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "cleaned_orders.json"
with open(output_file, "w") as f:
    json.dump(valid_orders, f, indent=2)