# Name:Tyshaun Harvey-Martinez
# Assignment: Compund Interest
# Reflection: I liked how we used python to calculate future values it was really interesting and fun.
#             I didn't really understand how to enter the formula at first but once I looked in the book and the assignment instructions, after that I was fine.           
#             So I could divide the interest rate by the compouding periods before I added 1. 
#            1.How to use formula in python
#            2.How to calculate future values in python
#            3.How to format numbers in python with decimal places


f_PV_THM = float(input("Enter the starting principal: ") )

f_R_THM = float(input("Enter the annual interest rate: ") )

f_r_THM = f_R_THM / 100

f_t_THM = float(input("How many times per year is the interest compounded?: ") )

i_m_THM = int(input("For how many years will the account earn interest?: ") )

f_FV_THM = f_PV_THM * (1 + f_r_THM / i_m_THM) ** (i_m_THM * f_t_THM)


print(f"At the end of 2 years you will have: ${f_FV_THM:,.2f}")
