# Name: Tyshaun Harvey-Martinez
# List and Real Estate Analyzer
# I liked how we were able to use and practice with input validation along with being able to write our own input function, I thought it fun and interesting.
# Not being able to get the Median calculations correct for both length list along with matching the currency output format were some things i struggled with.
# With the Planetary weights project i could use the list to store the planet weights, then calculate the weight average and find which planet weighs the most. 

def getFloatInput(sPromptTHM):
    """Prompt the user for a float, make sure that it is numeric and > 0, and then return it."""
    while True:
        try:
            fValueTHM = float(input(sPromptTHM))
            if fValueTHM > 0:
                return fValueTHM
            else:
                print("Input a number that is greater than 0.")
        except ValueError:
            print("Input a number that is greater than 0.")


def getMedian(listValuesTHM):
    """Calculate and return the median of a list of numbers.
    Must be written manually - no statistics.median
    """
    listSortedTHM = sorted(listValuesTHM)
    iCountTHM = len(listSortedTHM)

    if iCountTHM % 2 == 1:
        iMiddleIndexTHM = iCountTHM // 2
        return listSortedTHM[iMiddleIndexTHM]
    else:
        iMiddleIndexTHM = iCountTHM // 2
        return (listSortedTHM[iMiddleIndexTHM - 1] + listSortedTHM[iMiddleIndexTHM]) / 2


def main():
    listSalesPricesTHM = []
    while True:
        fSalesPriceTHM = getFloatInput("Enter Property sales value: ")
        listSalesPricesTHM.append(fSalesPriceTHM)

        while True:
            sContinueTHM = input("Enter another value Y or N: ").strip().upper()
            if sContinueTHM in ("Y", "N"):
                break

        if sContinueTHM == "N":
            break

    listSalesPricesTHM.sort()

    for iIndexTHM, fPriceTHM in enumerate(listSalesPricesTHM, start=1):
        print(f"Property {iIndexTHM} $ {fPriceTHM:,.2f}")


    fMinimumTHM = min(listSalesPricesTHM)
    fMaximumTHM = max(listSalesPricesTHM)
    fTotalTHM = sum(listSalesPricesTHM)
    fAverageTHM = fTotalTHM / len(listSalesPricesTHM)
    fMedianTHM = getMedian(listSalesPricesTHM)
    fCommissionTHM = fTotalTHM * 0.03

    print(f"Minimum:    $ {fMinimumTHM:,.2f}")
    print(f"Maximum:    $ {fMaximumTHM:,.2f}")
    print(f"Total:      $ {fTotalTHM:,.2f}")
    print(f"Average:    $ {fAverageTHM:,.2f}")
    print(f"Median:     $ {fMedianTHM:,.2f}")
    print(f"Commission: $ {fCommissionTHM:,.2f}")



if __name__ == "__main__":
    main()



        

        
    


    
