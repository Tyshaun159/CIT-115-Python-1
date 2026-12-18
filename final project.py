# Name:Tyshaun Harvey-Martinez
# Assignment:Final Project
# Reflection: I liked how we got to craete a mini banking system with this project, It was fun to experiment with and see the different outcomes.
# I also liked how it tied everything togeather by having us use menus, input validation, lists and file output.
# Fixing my errors and getting to finnaly see my code fully work was very rewarding with this project.
# The Hardest part for my were all and the typos since it was a really long and comlicapted code along with trying to get the formatting right with the transaction history box. 
# I Feel like I have learned a lot this semester with python. Starting with the fundamnetals of python: how variable, conditonals,
# loops, functions, lists, exception handling and other things work in python.
# Early projects helped prepare me for this with input validation and menus showing me to keep coding until data is good and ideal.
# Later projects like the code list and real estate analyzer showed how to use list, tuples and with this chapter s-strings.
# I was able to put everything i learned this semester into this one project and it was fun doing so and can't wait to do so again.

def PromptForInputTHM(sPromptTHM):
    """Keep asking until a valid positive number (can have decimals) is entered."""
    while True:
        try:
            fValueTHM = float(input(sPromptTHM))
            if fValueTHM > 0:
                return fValueTHM
            else:
                print("Enter a number that is > 0.")
        except ValueError:
            print("Enter a number that is > 0.")


def DepositTHM(fBalanceTHM, lstHistoryTHM):
    fAmountTHM = PromptForInputTHM("Enter deposit amount: ")
    fBalanceTHM += fAmountTHM
    lstHistoryTHM.append(("Deposited", fAmountTHM))
    print(f"Deposit successful! New Balance: $ {fBalanceTHM:,.2f}")
    return fBalanceTHM

def WithdrawTHM(fBalanceTHM, lstHistoryTHM):
    fAmountTHM = PromptForInputTHM("Enter withdrawl amount: ")
    if fAmountTHM > fBalanceTHM:
        print("Insufficient funds.")
    else:
        fBalanceTHM -= fAmountTHM
        lstHistoryTHM.append(("Withdrew", fAmountTHM))
        print(f"Withdrawl successful! New Balance: $ {fBalanceTHM:,.2f}")
    return fBalanceTHM

def CheckBalanceTHM(fBalanceTHM):
    print(f"Your current balance is: $ {fBalanceTHM:,.2f}")

def TransactionHistoryTHM(lstHistoryTHM):
    print("Transaction History:")
    print("+------------------------------------+")
    if not lstHistoryTHM:
        print("| No transactions                   |")
    else:
        for sTypeTHM, fAmtTHM in lstHistoryTHM:
            sLineTHM = f"| {sTypeTHM}:".ljust(18) + f"$ {fAmtTHM:>10,.2f} |"
            print(sLineTHM)
    print("+------------------------------------+")


def InterestApplicationTHM(fBalanceTHM, lstHistoryTHM): 
    if fBalanceTHM == 0:
        print("Balance is 0 and no interest will be calculated")
        return fBalanceTHM

    fRateTHM = PromptForInputTHM("Enter Interest rate: ")
    fInterestTHM = fBalanceTHM * (fRateTHM / 100 / 12)
    fBalanceTHM += fInterestTHM
    lstHistoryTHM.append(("Interest", fInterestTHM))
    print(f"Interest applied: {fInterestTHM:,.2f}! New balance: $ {fBalanceTHM:,.2f}")
    return fBalanceTHM

def ProduceStatementTHM(lstHistoryTHM):
    """Write all transactions to a file named with initials ."""
    sFileNameTHM = "TyshaunBankStatements.txt"
    with open(sFileNameTHM, "w") as fileTHM:
        fileTHM.write("Bank Statement\n")
        fileTHM.write("=============================\n")
        if not lstHistoryTHM:
            fileTHM.write("No transactions\n")
        else:
            for sTypeTHM, fAmtTHM in lstHistoryTHM:
                fileTHM.write(f"{sTypeTHM}: $ {fAmtTHM:,.2f}\n")
        fileTHM.write("=============================\n")
    print("Thank you for using the banking system and Statement Generated. Goodbye!")


def main():
    fBalanceTHM = 0.0
    lstHistoryTHM = []

    print ("Welcome to Tyshaun's Python Mini Banking System")

    while True:
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")

        try:
            iOptionTHM = int(input("Choose an option (1-6): "))  
        except ValueError:
            print("Please enter a number between 1 and 6,")
            continue

        if iOptionTHM == 1:
            fBalanceTHM = DepositTHM(fBalanceTHM, lstHistoryTHM)
        elif iOptionTHM == 2:
            fBalanceTHM = WithdrawTHM(fBalanceTHM, lstHistoryTHM)
        elif iOptionTHM == 3:
            CheckBalanceTHM(fBalanceTHM)
        elif iOptionTHM == 4:
            TransactionHistoryTHM(lstHistoryTHM)
        elif iOptionTHM == 5:
            fBalanceTHM = InterestApplicationTHM(fBalanceTHM, lstHistoryTHM)
        elif iOptionTHM == 6:
            ProduceStatementTHM(lstHistoryTHM)
            break
        else:
            print("Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()
        

