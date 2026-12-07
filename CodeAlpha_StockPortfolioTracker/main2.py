stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0
portfolio = []

while True:
    stock = input("Enter stock name (or 'done' to finish): ").strip().upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid number.")
        continue

    investment = stock_prices[stock] * quantity
    portfolio.append({
        "stock": stock,
        "quantity": quantity,
        "investment": investment
    })
    total_investment += investment

    print("Investment:", investment)
print("\n------ PORTFOLIO SUMMARY ------")

for item in portfolio:
    print("Stock:", item["stock"])
    print("Quantity:", item["quantity"])
    print("Investment:", item["investment"])
    print("-------------------------------")

print("Total Investment:", total_investment)
if not portfolio:
    print("No stocks were added to the portfolio.")
else:
    with open("portfolio.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")
        file.write("-----------------------\n")

        for item in portfolio:
            file.write(f"Stock: {item['stock']}\n")
            file.write(f"Quantity: {item['quantity']}\n")
            file.write(f"Investment: {item['investment']}\n")
            file.write("-----------------------\n")

        file.write(f"Total Investment: {total_investment}\n")

    print("Portfolio saved successfully!")