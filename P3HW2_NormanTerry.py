# Terry Norman
# March 23, 2026
# P3HW2
# This program calculates an employee's pay including overtimen using specific pay rates and hours worked.
print()
# -------------Pseudocode----------------
# 1. Ask user for employee name
# 2. Ask user for hours worked
# 3. Ask user for pay rate
# 4. If hours worked is greater than 40
#     overtime hours = hours worked - 40
#     overtime pay = overtime hours * (pay rate * 1.5)
#     regular pay = 40 * pay rate
#    Else
#     overtime hours = 0
#     overtime pay = 0
#     regular pay = hours worked * pay rate
print()
#--------Input--------
employee_name = input("Enter employee name: ")
hours_worked = float(input("Enter hours worked: "))
pay_rate = float(input("Enter pay rate: "))
print()
print("-------------Results-------------")
#--------Process--------
if hours_worked > 40:
    overtime_hours = hours_worked - 40
    overtime_pay = overtime_hours * (pay_rate * 1.5)
    regular_pay = 40 * pay_rate
else:
    overtime_hours = 0
    overtime_pay = 0
    regular_pay = hours_worked * pay_rate
#--------Output--------
print(f"Employee Name: {employee_name}")

# Header row
print(f"{'Hours Worked':<15}{'Pay Rate':<12}{'0vertime Hours':<15}{'Overtime Pay':<18}{'Regular Pay':<15}{'Gross Pay':<12}")
# Data row
print(f"{hours_worked:<15.2f}${pay_rate:<12.2f}${overtime_hours:<12.1f}${overtime_pay:<18.2f}${regular_pay:<14.2f}${regular_pay + overtime_pay:<12.2f}")

