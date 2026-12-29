stocks = {
    "TCS": {"buy": 200, "current": 240},
    "INFY": {"buy": 300, "current": 270},
    "WIPRO": {"buy": 150, "current": 155}
}

def observe(buy,current):
   return ((current-buy)/buy)*100
   
def decide(return_pca):
   if return_pca>=10:
      return "Profit Alert"
   elif return_pca<=-5:
      return "Risk Alert"
   else:
      return "Monitor Stock"

def act(stock_name, return_pca, decision):
   print(stock_name,":",return_pca,":",decision)

for stock_name,data in stocks.items():
   buy=data["buy"]
   current=data["current"]
   return_pca=observe(buy,current)
   decision=decide(return_pca)
   act(stock_name,return_pca,decision)
   
      
