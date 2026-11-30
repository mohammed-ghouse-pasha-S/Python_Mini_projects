code = input("Enter the code: ")
code = code.strip().upper()
check = [code.startswith('ABC'), len(code) == 8, code[-4].isdigit()]
valid = all(check)
print(f"product code: {code}")
print(f"starts with ABC: {check[0]}")
print(f"product length 8: {check[1]}")
print(f"last 4 are digits: {check[2]}")
print(f"The code is valid: {valid}")

