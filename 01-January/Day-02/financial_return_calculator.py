def calculate_return(buy, sell, quantity):
    investment = buy * quantity
    selling_value = sell * quantity
    profit = selling_value - investment
    return_pct = (profit / investment) * 100

    return investment, selling_value, profit, return_pct

investment, selling, profit, return_pct = calculate_return(150, 180, 20)

print("Investment:", investment)
print("Selling Value:", selling)
print("Profit:", profit)
print(f"Return: {return_pct:.2f}%")
