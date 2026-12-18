# Name: Tyshaun Harvey-Martinez
# Assignment: Tempature converter
# Reflection: I liked how we had to calculate tempatures and compare what their equivalents would be.
#             I definetly struggled with the if, elif and else as i was getting errors and issues with the code in that area but i eventually figured it out.
#             If/else allows you to make descisons and execute code based on if a condition is true or false. While if/elif/else evaluates conditions from top to bottom and stops once it finds the first true condition.
#             I used if/elif/else
#             1. Learned how to convert tempatures from fahrenheit to celsius in python.
#             2. learned how to use if/elif/else statements to make decisions in python.
#             3. Using variables, user input and the round fucntion to calculate and get answers in decimal place.




print("Tyshaun's Temp Converter")

fltTempEnteredTHM = float(input("Enter a temperture: ") )
strTempTypeTHM = input("Is the temp F for Farenheit or C for Celsius?: ")

if strTempTypeTHM == "F" or strTempTypeTHM == "f":
    fltCelsiusTHM = (5.0 / 9.0) * (fltTempEnteredTHM - 32)
    print("The Celsius equivalent is:", round(fltCelsiusTHM, 1))

elif strTempTypeTHM == "C" or strTempTypeTHM == "c":
    fltFahrenheitTHM = (9.0 / 5.0) * fltTempEnteredTHM + 32
    print("The Fahrenheit equivalent is:", round(fltFahrenheitTHM, 1))


else:
    print("Is the temp F or C")




