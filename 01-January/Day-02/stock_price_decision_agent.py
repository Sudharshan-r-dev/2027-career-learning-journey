stocks = {
    "TCS": 180,
    "INFY": 350,
    "WIPRO": 250,
    "RELIANCE": 150
}

def decide(price):
    if price<200:
        return "BUY"
    elif price>300:
        return "SELL"
    else:
        return "HOLD"
def act(stock_name,decision):
    print("STOCK NAME:",stock_name,"--->",decision)
for stock_name,price  in stocks.items():
    decision=decide(price)
    act(stock_name,decision)
