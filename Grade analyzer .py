# Name: Tyshaun Harvey-Martinez
# Assignment: Grade Analyzer
# Reflection: I liked tweaking and seeing the different outcomes with the grade averages i thought it was really fun and interesting. Working with numbers and doing math with the code is also very fun and enjoying for me as i'm a big numbers and math person. 
#             One of the things i struggled with was trying to find out how to drop the lowest grade, It took me some time to figure out and i even had to go back to the book and look at the things you posted for help. 
#             I found out by going back to the book and looking at what you posted about if/elif/else statements and how they work. Then went back to the assignment and used the if/elif/else statements to arrange the test average's in the correct grade values. 
#             I learned how to properly use if/elif/else statements when coding in python.
#             I learned how to correctly store test scores in variables and caculating averages using math operators
#             I learned how to compare numbers by comparing 4 test scores, finding the lowest grade then removing it from the average.




sNameTHM = input("Name of person that we are calculating the grades for: ")

iTest1THM = int(input("Test 1: "))
iTest2THM = int(input("Test 2: "))
iTest3THM = int(input("Test 3: "))
iTest4THM = int(input("Test 4: "))

sDropLowestTHM = input("Do you wish to drop the lowest grade Y or N?: ")

if iTest1THM < 0 or iTest2THM < 0 or iTest3THM < 0 or iTest4THM < 0:
    print("Test scores must be greater than 0.")
    exit()
if sDropLowestTHM != "Y" and sDropLowestTHM != "N":
    print("Enter Y or N to drop lowest grade.")
    exit()

if sDropLowestTHM == "Y":
    if iTest1THM <= iTest2THM and iTest1THM <= iTest3THM and iTest1THM <= iTest4THM:
        fAverageTHM = (iTest2THM + iTest3THM + iTest4THM) / 3
    elif iTest2THM <= iTest1THM and iTest2THM <= iTest3THM and iTest2THM <= iTest4THM:
        fAverageTHM = (iTest1THM + iTest3THM + iTest4THM) / 3
    elif iTest3THM <= iTest1THM and iTest3THM <= iTest2THM and iTest3THM <= iTest4THM:
        fAverageTHM = (iTest1THM + iTest2THM + iTest4THM) / 3
    else:
        fAverageTHM = (iTest1THM + iTest2THM + iTest3THM) / 3
else:
    fAverageTHM = (iTest1THM + iTest2THM + iTest3THM + iTest4THM) / 4

if fAverageTHM >= 97.0:
    sLetterGradeTHM = "A+"
elif fAverageTHM >= 94.0:
    sLetterGradeTHM = "A"
elif fAverageTHM >= 90.0:
    sLetterGradeTHM = "A-"
elif fAverageTHM >= 87.0:
    sLetterGradeTHM = "B+"
elif fAverageTHM >= 84.0:
    sLetterGradeTHM = "B"
elif fAverageTHM >= 80.0:
    sLetterGradeTHM = "B-"
elif fAverageTHM >= 77.0:
    sLetterGradeTHM = "C+"
elif fAverageTHM >= 74.0:
    sLetterGradeTHM = "C"
elif fAverageTHM >= 70.0:
    sLetterGradeTHM = "C-"
elif fAverageTHM >= 67.0:
    sLetterGradeTHM = "D+"
elif fAverageTHM >= 64.0:
    sLetterGradeTHM = "D"
elif fAverageTHM >= 60.0:
    sLetterGradeTHM = "D-"
else:
    sLetterGrade = "F"

print(f"{sNameTHM} test average is {fAverageTHM:.1f}")
print(f"Letter Grade for the test is: {sLetterGradeTHM}")



    


    
