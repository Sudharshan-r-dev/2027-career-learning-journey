entry = 200
stop_loss = 190
target = 220

prices = [200, 205, 215, 220, 225]

def decide(price, stop_loss, target):
    if price<=stop_loss:
        return "EXIT - STOP LOSS"
    elif price>=target:
        return "EXIT - TARGET"
    else:
        return "HOLD"
        

def act(price, decision):
    print(price,":",decision)

for price in prices:
   decision=decide(price,stop_loss,target)
   act(price,decision)
   if decision != "HOLD":
        break
