
# Stock Portfolio Tracker
# CodeAlpha Python Internship - Task 2

# Stock prices
stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1500,
    "RELIANCE": 2900,
    "WIPRO": 500,
    "HCL": 1600
}

portfolio = {}
total_investment = 0

print("================================")
print("     STOCK PORTFOLIO TRACKER")
print("================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} - Rs. {price}")

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Please enter a quantity greater than zero!")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    except ValueError:
        print("Please enter a valid number!")

print("\n========== YOUR PORTFOLIO ==========")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment

    print(f"{stock}: {quantity} shares x Rs. {price} = Rs. {investment}")

print("-----------------------------------")
print(f"Total Investment: Rs. {total_investment}")
print("===================================")
print("Thank you for using Stock Portfolio Tracker!")
