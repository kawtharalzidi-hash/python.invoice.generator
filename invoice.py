from datetime import date

TAX_RATE = 0.05  # ضريبة 5%
WIDTH = 60


def read_items():
    """يسأل المستخدم عن المنتجات ويرجعها في قائمة"""
    items = []
    while True:
        name = input("اسم المنتج (أو اكتب 0 للانتهاء): ").strip()
        if name == "0":
            break
        if name == "":
            print("لازم تكتب اسم المنتج.\n")
            continue
        try:
            qty = int(input("الكمية: "))
            price = float(input("السعر للوحدة: "))
        except ValueError:
            print("قيمة غير صحيحة، حاول مرة ثانية.\n")
            continue
        if qty <= 0 or price < 0:
            print("الكمية لازم أكبر من صفر والسعر ما يكون سالب.\n")
            continue
        items.append({"name": name, "qty": qty, "price": price})
        print("تمت الإضافة ✔\n")
    return items


def calculate(items):
    """يحسب المجموع والضريبة والإجمالي"""
    subtotal = sum(i["qty"] * i["price"] for i in items)
    tax = subtotal * TAX_RATE
    total = subtotal + tax
    return subtotal, tax, total


def build_invoice(number, customer, items, subtotal, tax, total):
    """يبني نص الفاتورة"""
    line = "=" * WIDTH
    thin = "-" * WIDTH
    out = []
    out.append(line)
    out.append("فاتورة / INVOICE".center(WIDTH))
    out.append(line)
    out.append(f"رقم الفاتورة: {number}")
    out.append(f"التاريخ: {date.today()}")
    out.append(f"العميل: {customer}")
    out.append(thin)
    out.append(f"{'المنتج':<25}{'الكمية':>6}{'السعر':>14}{'الإجمالي':>15}")
    out.append(thin)
    for i in items:
        row_total = i["qty"] * i["price"]
        out.append(f"{i['name'][:24]:<25}{i['qty']:>6}{i['price']:>14.3f}{row_total:>15.3f}")
    out.append(thin)
    out.append(f"{'المجموع:':<30}{subtotal:>30.3f}")
    out.append(f"{'الضريبة (' + str(int(TAX_RATE * 100)) + '%):':<30}{tax:>30.3f}")
    out.append(f"{'الإجمالي النهائي:':<30}{total:>30.3f}")
    out.append(line)
    out.append("شكرًا لتعاملكم معنا".center(WIDTH))
    return "\n".join(out)


def save_invoice(number, text):
    """يحفظ الفاتورة في ملف نصي"""
    filename = f"invoice_{number}.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(text)
    return filename


def main():
    print("=== مولّد الفواتير ===\n")
    customer = input("اسم العميل: ").strip()
    number = input("رقم الفاتورة: ").strip()
    print()

    items = read_items()
    if not items:
        print("ما أضفت أي منتج، تم الإلغاء.")
        return

    subtotal, tax, total = calculate(items)
    invoice = build_invoice(number, customer, items, subtotal, tax, total)

    print("\n" + invoice)
    filename = save_invoice(number, invoice)
    print(f"\nتم حفظ الفاتورة في الملف: {filename}")


main()
