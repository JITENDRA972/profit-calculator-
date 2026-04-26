print("---Profit Calculator---")

income = float(input(" Enter Total Income: RM"))
expenses = float(input("Enter Total Expenses: RM"))

profit = income - expenses

if profit > 0:
    print(f"you have earned RM{profit}")
    
elif profit < 0:
    print(f"you have lost RM{abs(profit)}")
    
else:
    print("you didnt earn or lose money")
