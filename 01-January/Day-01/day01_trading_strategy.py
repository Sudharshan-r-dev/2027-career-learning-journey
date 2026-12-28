prices = [180, 210, 260, 195, 240, 280]

for price in prices:
    if price<200:
        print(price,"BUY")
    elif price>250:
        print(price,"SELL")
    else:
        print(price,"HOLD")
