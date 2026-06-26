salary = int(input("Enter your salary: "))
tax = 0

if salary <= 250000:
    tax = 0
    print("No tax")
    
elif salary <= 500000:
    tax = (salary - 250000) * 5 / 100
    print("Tax =", tax)
    
elif salary <= 1000000:
    tax = 250000 * 5 / 100 + (salary - 500000) * 7 / 100
    print("Tax =", tax)
    
else:  # salary > 1000000
    tax = 250000 * 5 / 100 + 500000 * 7 / 100 + (salary - 1000000) * 10 / 100
    print("Tax =", tax)