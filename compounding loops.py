# Name: Tyshaun Harvey-Martinez
# Assignment:Code Compounding Interest Loops
# Reflection:
# I really liked how we used compunding loops to show how compoud interest grows money month by month, really fun and interesting to work with.
# Also had fun with making the code look neat by using newline escape sequence to make the code look neater when you run it. 
# Since it was a really long code I struggled with making sure my varibles and functions were properly named and had hungarian notation.
# Both loops are use for repitition, specifically the for loop is for when you already how many times you have to repeat.
# A while loop is best used when you need to keep going until a condirion becomes true.
# I used a for loop for the fixed number of months and a while loop for the months to reach since couldn't predict the number of months it would take.
# There are several loops in the code: Validation loops for input which five and then one while loop and then one for loop.
# 1. learning how to use try/except with while loops to get proper numeric input
# 2. To see how monthly compouding works by adding interest to the balance
# 3. The differences a for loop and a while loop which is the first one has knonwn iterations while the second has unknown iterations.


while True:
    try:
        fDepositTHM = float(input("Enter the initial Deposit amount: "))
        if fDepositTHM > 0:
            break
        else:
            print("Error: Deposit must be a positive number.")
    except ValueError:
        print("Error: Deposit must be a numeric value.")

while True:
    try:
        fInterestRatePercentageTHM = float(input("Enter the Interest Rate Percentage: "))
        if fInterestRatePercentageTHM > 0:
            break
        else:
            print("Interest Rate Percentage must be a positive number.")
    except ValueError:
        print("Interest Rate Percentage must be a numeric value.")

while True:
    try:
        iNumberOfMonthsTHM = int(input("Enter the Number of Months: "))
        if iNumberOfMonthsTHM > 0:
            break
        else:
            print("Number of the Months must be a positive integer.")
    except ValueError:
            print("Number of Months must be a whole number.")

while True:
    try:
        fGoalTHM = float(input("Enter your saving Goal amount: "))
        if fGoalTHM >= 0:
            break
        else:
            print("Goal cannot be negative.")
    except ValueError:
        print("Goal must be a numeric value.")

fMonthlyInterestRateTHM = fInterestRatePercentageTHM / 12

print("\n----- Compounding for the requested number of months -----")
fAccountBalanceTHM = fDepositTHM

for iMonthTHM in range(1, iNumberOfMonthsTHM + 1):
    fInterestForMonthTHM = fAccountBalanceTHM * fMonthlyInterestRateTHM
    fAccountBalanceTHM = fAccountBalanceTHM + fInterestForMonthTHM
    print(f"month {iMonthTHM}: Account Balance = ${fAccountBalanceTHM:,.2f}")

print("\n----- Calculating months needed to reach Goal -----")
fCompoundedBalanceTHM = fDepositTHM
iMonthsToGoalTHM = 0

while fCompoundedBalanceTHM < fGoalTHM:
    fInterestForMonthTHM = fCompoundedBalanceTHM * fMonthlyInterestRateTHM
    fCompoundedBalanceTHM = fCompoundedBalanceTHM + fInterestForMonthTHM
    iMonthsToGoalTHM = iMonthsToGoalTHM + 1

print(f"It will take {iMonthsToGoalTHM:,} months to reach your goal of ${fGoalTHM:,.2f}")
        
