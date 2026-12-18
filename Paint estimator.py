# Name: Tyshaun Harvey-Martinez
# Assignment: Paint Estimator 
# Reflection: 
# What i liked about this asssignment is how we made a real world problem into smaller pieces.
# Being able to work with mutiple functions made the whole thing much cleaner and clearer to work with. 
# One thing that i struggled with was getting the data validation loop inside of the getFloatInput along with lining up the code since it was long one.
# Also trying to make sure that the gallons were rounded up correctly with how the math module had it.
# A function is a block of a code that is named and peforms specific task. You can define them by using a keyword, then giving it a name and listing paramteters needed in parentheses, then lastly write the statements that do the work for the function.
# 1. Functions can let you reusue the same logic in mutiple areas without having to copy any code.
# 2. Functions can help make a program easier to read, debug, and readily maintain due to every single piece being clean and easy to read.


import math

def getFloatInput(sPromptTHM):
    while True:
        try:
            fValueTHM = float(input(sPromptTHM))
            if fValueTHM > 0:
                return fValueTHM
            else:
                print("Error: Value must be a positive number.")
        except ValueError:
            print("Error: Please enter a valid numeric value.")
def getGallonsOfPaint(fWallSpaceTHM,fFeetPerGallonTHM):
    fGallonsTHM = fWallSpaceTHM / fFeetPerGallonTHM
    iGallonsTHM = math.ceil(fGallonsTHM)
    return iGallonsTHM

def getLaborHours(fLaborHoursPerGallonTHM,iTotalGallonsTHM):
    fLaborHoursTHM = fLaborHoursPerGallonTHM * iTotalGallonsTHM
    return fLaborHoursTHM

def getLaborCost(fLaborHoursTHM, fLaborChargePerHourTHM):
    fLaborCostTHM = fLaborHoursTHM * fLaborChargePerHourTHM
    return fLaborCostTHM

def getPaintCost(iTotalGallonsTHM, fPaintPriceTHM):
    fPaintCostTHM = iTotalGallonsTHM * fPaintPriceTHM
    return fPaintCostTHM

def getSalesTax(sStateTHM):
    sStateUpperTHM = sStateTHM.upper()
    if sStateUpperTHM == "CT":
        return 0.06
    elif sStateUpperTHM == "MA":
        return 0.0625
    elif sStateUpperTHM == "ME":
        return 0.085
    elif sStateUpperTHM == "NH":
        return 0.0
    elif sStateUpperTHM == "RI":
        return 0.07
    elif sStateUpperTHM == "VT":
        return 0.06
    else:
        return 0.0

def showCostEstimate(iGallonsTHM, fHoursTHM, fPaintCostTHM, fLaborCostTHM,
                     fTaxTHM, fTotalCostTHM, sLastNameTHM):

    sOutputTHM = ( f"Gallons of paint: {iGallonsTHM}\n" f"Hours of labor: {fHoursTHM:.1f}\n" f"Paint charges: ${fPaintCostTHM:,.2f}\n" f"Labor charges: ${fLaborCostTHM:,.2f}\n"f"Tax: ${fTaxTHM:,.2f}\n"f"Total cost: ${fTotalCostTHM:,.2f}\n")
    

    print(sOutputTHM, end="")

    sFileNameTHM = sLastNameTHM + "_PaintJobOutput.txt"
    with open(sFileNameTHM, "w") as fFileTHM:
        fFileTHM.write(sOutputTHM)

    print(f"File: {sFileNameTHM} was created.")

def main():
    fWallSpaceTHM = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceTHM = getFloatInput("Enter paint price per gallon: ")
    fFeetPerGallonTHM = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallonTHM = getFloatInput("How many labor hours per gallon: ")
    fLaborChargePerHourTHM = getFloatInput("Labor charge per hour: ")

    sStateTHM = input("State job is in: ")
    sLastNameTHM = input("Customer Last Name: ")

    iGallonsTHM = getGallonsOfPaint(fWallSpaceTHM, fFeetPerGallonTHM)
    fLaborHoursTHM = getLaborHours(fLaborHoursPerGallonTHM, iGallonsTHM)
    fLaborCostTHM = getLaborCost(fLaborHoursTHM, fLaborChargePerHourTHM)
    fPaintCostTHM = getPaintCost(iGallonsTHM, fPaintPriceTHM)

    fTaxRateTHM = getSalesTax(sStateTHM)
    fTaxAmountTHM = (fPaintCostTHM + fLaborCostTHM) * fTaxRateTHM
    fTotalCostTHM = fPaintCostTHM + fLaborCostTHM + fTaxAmountTHM

    showCostEstimate(
        iGallonsTHM, fLaborHoursTHM, fPaintCostTHM,
        fLaborCostTHM, fTaxAmountTHM, fTotalCostTHM, sLastNameTHM
    )

main()

    
    

        
     
    
    
                  



    
