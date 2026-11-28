# Salary Slip Calculator

empName = input("Enter Employee Name: ")
basicSalary = int(input("Enter Basic Salary: "))
bonusAmount = int(input("Enter Bonus Amount: "))
taxPercentage = int(input("Enter Tax Percentage: "))

# Calculation 
grossSalary = basicSalary + bonusAmount
taxAmount = (grossSalary * taxPercentage) / 100
netSalary = grossSalary - taxAmount

print("\n------------------- Salary Slip -------------------")
print("Salary Slip for Employee: ", empName)
print("---------------------------------------------------")
print("Employee Name: ", empName, "\nBasic Salary: ", basicSalary, "\nBonus Amount: ", bonusAmount, "\nTax Amount: ", taxAmount)
print("Gross Salary: ", grossSalary, "\nTax Amount: ", taxAmount, "\nNet Salary: ", netSalary)