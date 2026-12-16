from datetime import date

TAX_RATE = 0.05  # 5% tax
WIDTH = 60


def read_items():
    """Ask the user for items and return them as a list."""
    items = []
    while True:
        name = input("Item name (or 0 to finish): ").strip()
        if name == "0":
            break
        if name == "":
            print("Item name cannot be empty.\n")
            continue
        try:
            qty = int(input("Quantity: "))
            price = float(input("Unit price: "))
        except ValueError:
            print("Invalid value, please try again.\n")
            continue
        if qty <= 0 or price < 0:
            print("Quantity must be greater than zero and price cannot be negative.\n")
            continue
        items.append({"name": name, "qty": qty, "price": price})
        print("Item added.\n")
    return items


def calculate(items):
    """Calculate subtotal, tax, and total."""
    subtotal = sum(i["qty"] * i["price"] for i in items)
    tax = subtotal * TAX_RATE
    total = subtotal + tax
    return subtotal, tax, total


def build_invoice(number, customer, items, subtotal, tax, total):
    """Build the invoice text."""
    line = "=" * WIDTH
    thin = "-" * WIDTH
    out = []
    out.append(line)
    out.append("INVOICE".center(WIDTH))
    out.append(line)
    out.append(f"Invoice No: {number}")
    out.append(f"Date: {date.today()}")
    out.append(f"Customer: {customer}")
    out.append(thin)
    out.append(f"{'Item':<25}{'Qty':>6}{'Price':>14}{'Total':>15}")
    out.append(thin)
    for i in items:
        row_total = i["qty"] * i["price"]
        out.append(f"{i['name'][:24]:<25}{i['qty']:>6}{i['price']:>14.3f}{row_total:>15.3f}")
    out.append(thin)
    out.append(f"{'Subtotal:':<30}{subtotal:>30.3f}")
    out.append(f"{'Tax (' + str(int(TAX_RATE * 100)) + '%):':<30}{tax:>30.3f}")
    out.append(f"{'TOTAL:':<30}{total:>30.3f}")
    out.append(line)
    out.append("Thank you for your business".center(WIDTH))
    return "\n".join(out)


def save_invoice(number, text):
    """Save the invoice to a text file."""
    filename = f"invoice_{number}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    return filename


def main():
    print("=== Invoice Generator ===\n")
    customer = input("Customer name: ").strip()
    number = input("Invoice number: ").strip()
    print()

    items = read_items()
    if not items:
        print("No items were added. Cancelled.")
        return

    subtotal, tax, total = calculate(items)
    invoice = build_invoice(number, customer, items, subtotal, tax, total)

    print("\n" + invoice)
    filename = save_invoice(number, invoice)
    print(f"\nInvoice saved to: {filename}")


main()
