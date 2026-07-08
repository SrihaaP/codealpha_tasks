# CodeAlpha - Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 210,
    "TSLA": 320,
    "GOOGL": 180,
    "MSFT": 450,
    "AMZN": 200
}

print("=" * 55)
print("        CODEALPHA STOCK PORTFOLIO TRACKER")
print("=" * 55)

total_value = 0

while True:
    print("\nAvailable Stocks:")
    for stock in stock_prices:
        print("-", stock)

    stock_name = input("\nEnter Stock Name (or type EXIT to finish): ").upper()

    if stock_name == "EXIT":
        break

    if stock_name in stock_prices:
        shares = int(input("Enter Number of Shares: "))

        investment = stock_prices[stock_name] * shares
        total_value += investment

        print("\n----- Investment Details -----")
        print("Stock :", stock_name)
        print("Price : $", stock_prices[stock_name])
        print("Shares:", shares)
        print("Value : $", investment)
    else:
        print("Invalid Stock Name!")

print("\n==============================")
print("Total Portfolio Value : $", total_value)
print("==============================")
print("Thank you for using CodeAlpha Stock Portfolio Tracker!")