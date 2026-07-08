from flask import Flask, render_template, request

app = Flask(__name__)

# Predefined stock prices
stock_prices = {
    "AAPL": 210,
    "TSLA": 320,
    "GOOGL": 180,
    "MSFT": 450,
    "AMZN": 200
}

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        stock = request.form["stock"].upper()
        shares = int(request.form["shares"])

        if stock in stock_prices:
            price = stock_prices[stock]
            investment = price * shares

            result = {
                "stock": stock,
                "price": price,
                "shares": shares,
                "investment": investment
            }
        else:
            result = {
                "error": "Invalid Stock Name!"
            }

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)