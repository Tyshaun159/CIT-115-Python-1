# Name: Tyshaun Harvey-Martinez
# Assignment: Planetary Weights
# Reflection: I liked how we had to caculate our weight on different planets, I thought that was very interesting.
#             I definitely struggled with trying to format everything correctly as i was getting a lot of errors everytime i tried to run the code  but i eventually got it running nicely.
#             I used the left alignment symbol on my output to make sure that everything was pushed to the left to make things look neat.
#           1.Formatting
#           2.using Output and Input  
#           3.Calculating with python

fMERCURY = .38
fVENUS = .91
fMOON = .165
fMARS = .38
fJUPITER = 2.34
fSATURN = .93
fURANUS = .92
fNEPTUNE = 1.12
fPLUTO = .066

sName =input("Input name: ")

fWeightTHM =float ( input(f"{sName} what is your weight: ") )

fMercuryWeight = fWeightTHM * fMERCURY
fVenusWeight = fWeightTHM * fVENUS
fMoonWeight = fWeightTHM * fMOON
fMarsWeight = fWeightTHM * fMARS
fJupiterWeight = fWeightTHM * fJUPITER
fSaturnWeight = fWeightTHM * fSATURN
fUranusWeight = fWeightTHM * fURANUS
fNeptuneWeight = fWeightTHM * fNEPTUNE
fPlutoWeight = fWeightTHM * fPLUTO

print(f"Mercury:     {fMercuryWeight:>10.2f}")
print(f"Venus:       {fVenusWeight:>10.2f}")
print(f"Moon:        {fMoonWeight:>10.2f}")
print(f"Mars:        {fMarsWeight:>10.2f}")
print(f"Jupiter:     {fJupiterWeight:>10.2f}")
print(f"Saturn:      {fSaturnWeight:>10.2f}")
print(f"Uranus:      {fUranusWeight:>10.2f}")
print(f"Neptune:     {fNeptuneWeight:>10.2f}")
print(f"Pluto:       {fPlutoWeight:>10.2f}")

