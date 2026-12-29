customers = {
    "Arun": 750,
    "Vijay": 580,
    "Kumar": 680,
    "Ravi": 800
}

def decide(score):
    if score >= 750:
        return "APPROVED"
    elif score >= 650:
        return "MANUAL REVIEW"
    else:
        return "REJECTED"

def act(name, decision):
    print(name, "----->", decision)

for name, score in customers.items():
    decision = decide(score)
    act(name, decision)
