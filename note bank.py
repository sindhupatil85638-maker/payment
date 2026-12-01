name = input("Enter a employee name:")
id = input("Enter a employee id:")
wage= float(input("Enter a hourly wage:"))
hours = float(input("Enter a overtime hours:"))
amout = hours * wage * 1.5 
print("employee id:",id)
print("Overtime time:",amout)