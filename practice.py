name = "ghouse"
city = "coimbatore"
date = "2025-08-15"
print(f"{name} lives in {city}")
print(date.split("-"))
print(date[:4])
name = input("USER NAME")
print(f"hello,{name}!")
#-------------------------------------------------------------------

data = "968-Maria, ( D@t@ Engineer ) ;; 27y  "
data = data.replace("968-","")
data = data.replace(",","")
data = data.replace("(","|")
data = data.replace("@","a")
data = data.replace(")","|")
data = data.replace(";;","")
data = data.replace("y","")
data = data.strip()

part = data.split("|")
name = part[0].strip()
roll = part[1].strip().lower()
age  = part[2].strip()

print("name:",name)
print("role:",roll)
print("AGE:",age)

#----------------------------------------------------------------------
