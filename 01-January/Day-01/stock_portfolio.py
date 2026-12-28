prices = [200, 250, 180, 250, 300]

stock = {
    "name": "TCS",
    "buy_price": 200,
    "sell_price": 250,
    "quantity": 10
}

invesnment=stock["buy_price"]*stock["quantity"]
Selling=stock["sell_price"]*stock["quantity"]
profit=Selling-invesnment
return_pca=( profit / invesnment ) *100


print("Stock Prices:",prices)
print("Highest Price:",max(prices))
print("Lowest Price",min(prices))
print("Unique Prices:",set(prices))
print("Stock Name:",stock["name"])
print("Buying Price:",stock["buy_price"])
print("Selling Price:",stock["sell_price"])
print("Quantity:",stock["quantity"])

print("Total Investment:",invesnment)
print("Total Selling Value:",Selling)
print("Total Profit:",profit)
print("Return Percentage:",return_pca)

print(stock.get("Sector"))

assert invesnment == 2000
assert Selling == 2500
assert profit == 500
assert return_pca == 25
assert len(set(prices)) == 4

print("All tests passed!")

