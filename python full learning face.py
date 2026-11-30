print("hello world")
# print function 
#-- print is a build in function that display message on the output screen to communicat with users
print("HI")

# WHAT IS FUNCTION 
#-- what we are giving in inout and what we are expecting for output 
#--build-in FUCTION(int,char)
#--THIRD-party libraries FUNCTION(pandas,numoy,pyspark)
#--user-define function 

# BUILD-IN-FUNCTION
print("hello")
print('hello') # we can use single ' ' also
print('-----------------')
print('    LEARN PYTHIN   ')
print('------------------')

#-------------------------------------------------------------------------------------------------------------------------------------
#ESCAPE SEQUENCE 
#-- \"  \'  \\  \n  \t  \b  (special character)
#-- \" ESSCAPE DOUBLE QUOTE  allow you to include a "witout ending it.
print("Hi \"python\"") 
print('hi "python"')

#--\\ use real backslach \ not as start of an escape sequence 
print("path: c:\\user\\name")

#--\n adds a new line, it moves the next text that comes after to the next line 
print('message 1')
print()
print('message 2')

print('message 1\n')
print('messsage 2')

print('message1\n\nmessage2')

#--\t escape tab (adds a tabs space)
print("message1\tmessage2")

#(print CHALLENGE)
print("Your learning path:\n\t- Python Basics\n\t- Data Enginerring\n\t- AI")

#Triple quotes (allows us to write text multiple line strings)
print("""your learning path:
\t-Python Basics 
\t-Data Enginerring
\t-AI""")
#print is a build in function , display meassage in output for users, use case(communication, shows results debugg, test)
#----------------------------------------------------------------------------------------------------------------------------------------------------
#(VERAIBLES)
#A veriable is a name you create to store a value so you can use it late in your code 
#(HOW VARIABLES WORKS)
X = 1
print(X)
X = 2
print(X)
Y = X + 3
print(Y)
#practices with variables 
print("my name is ghose pasha")
print("ghouse is learning python")
print("ghouse wants to become a python export\n")

#using variable to change the name 
name = "Pasha"
print("my name is ghose",name)
print(name,"is learning python")
print(name,"wants to become a python export\n")

#NOTE = python excute the code line by line 

name = "Pasha"
language = "python"
print("my name is ghose",name)
print(name,"is learning ",language)
print(name,"wants to become",language,"export")

#practices with variables 
websites = "info@datawithbaraa.com"
print(websites,"\nsupport@ghouse\nwww.datawithghouse ")

#make program dynamic, name to store the value, stored in memory, resuable anutime, updatable anytime 
#--------------------------------------------------------------------------------------------------------------------------------------
#(INPUT() FUNCTION)
# input function is a built in fiunction that stops your program to get user input 
input("Enter your name:")

name = input("ENTER YOUR NAME:")
print("you are",name)

#HARD-CODE(STATIC)VALE = fixes pices of data written directly into your code that can never change during the runtime 
#DYNAMIC = can be change during the run time also 

name = input("ENTER YOUR NAME:")
country = "INDIA"
print(name,"comes from",country)
#-------------------------------------------------------------------------------------------------------------------------------------------
#DATA TYPES 
#NOTE = pythone automatically detect data type 
#NOTE = DYNAMIC: data types can change any time 
#NOTHING = NO VALUES (NONE)
#SINGLE VALUES (INT(19),FLOAT(2.3),STRING("HELLO"),BOOLEAN(TRUE,FALES))---------this are primative data type 
#MULTIPAL VALUES (LIST([1,2,3]),SET({1,2},DICTIONARY{A:1,B:2}),TUPLE('0','c','v'))

#Int(whole number without decimals)
a = 0
b = 2
#float(number with decimal point)
a = 2.0
b = 3.0
#String(represent text or a sequence of characters - written inside single or double quotes)
a = "ghouse"
b = 'pasha'
c = "123"
#BOOL(bolean can be either true or fales - used to handel logic and decision makeing)(KSENTASIVE the first letter must be CAPITAL)
a = True
b = False
#NONE(means "no values", "nothing"or"unknown" - its used to show the absence of any data)
a = None
#BLANK(is a string with no characters inside, it is not same as none)
a =""
#white sapce
a = " " 

#DATA TYPE, FUNCTION, METHODS 
#FUNCTION (STANDALONE FUNCTION(print(),type())), (METHODS FUNCTION(upper(),replace())), (OPERATIONS FUNCTIONS(-,+,/))
#NOTE = this function came from standard python libarary

#STANDARD LIBARARY -> BUILT-IN MODULE -> FUNCTION(LEN(),TYPES(),PRINT())
#                                     -> CLASS STRING(UPPER(),REPLACE())
#                                     -> CLASS INT(TO.BITE())
#STANDARD LIBARARY -> MATH MODUAL -> FUNCTION(OBS(),FOUND(),floor())

#NOTE = FUNCTION- independent block of code ()
#SYNTAX = function_name(value)
print("hello")
type(50)

#NOTE = METHODS- functions belong to objects/classes 
#SYNTAX = values.method_name()
"hello".upper()
50 . bit_length()

text = "hello"
number = 40
#TYPE - return the data type of the value  
print(type(text))
print(type(number))
#LEN - gives the total count of iteam inside a values helping you measure its length for number it wont work 
print(type(len(text)))
#print(((len(number)))

#UPPER - convert all letters into upper case 
print(text.upper())
#BIT_LENGTH - RETURN THE LENGTH of a number in binary 
print(number.bit_length())


Age = 19
Height = 5.8
Name = "Mohammed Ghouse Pasha"
Student = True
values = None
print(Age,type(Age),(len(str(Age))))
print(Height,type(Height),(len(str(Height))))
print(Name,type(Name),len(Name))
print(Student,type(Student),bool(Student))
print(values,type(values),None)
#----------------------------------------------------------------------------------------------------------------------
#--------------STRING----------
#TYPES
name = "ghouse"
print(type(name))

age = 20
print(type(age))
#STR
age = 19
print("your age is:" + str(age))


#---MATH---
#len()
password = '1001a'
print(len(password))

#COUNT()
text = """
python is very easy 
python is powerfull
many people love python 
"""
print(text.count("python"))


#--TRANSFORMATION--
#replace() 
price = "1234,56"
print(price.replace(",","."))

phone_number = "123-444-555"
print(phone_number.replace("-",""))

price = "$1,2345"
print(price.replace("$","").replace(",",""))

phone_number = "+49 (176) 123-4567"
print(phone_number.replace("+","00").replace("(176)","178").replace("-","").replace(" ",""))

#STRING + STRING 
first_name = 'mohammed'
laste_name = 'pasha'
laste_name = first_name + " " +laste_name
print(laste_name)

folder = "c./Users/ghouse/"
file = "report.csv"
full_file_path = folder + file
print(full_file_path)

#F-STRING 
name = "ghouse"
age = 19
is_student = True
#biggner 
print("my name is" + name + "i am" + str(age) + "years old, Student status is" + str(is_student) )
#profissional 
print(f"my name is {name}, i am {age},years old, and student status is{is_student}")

print(f"2 + 3 = {2 +3}")
print(f"{{this is me}}")

#SPLIT()
name = "MOhammed-Ghouse-pasha"
print(name.split("-"))
stamp = "2020-12-12 14:12"
print(stamp.split(" "))

csv_file = "1234,max,IND,1902-12-12,M"
print(csv_file.split("-"))

#STRING REPETITION 
print("HA" * 3)
print("=" * 20)

#EXTRACTION 
#(INDEXING & SLICING)
#postive index left->right starts from 0 1 2 3 
#negative index right -> left -1 -2 -3 -4 

#SLICING can be extract group of character 
#syntax = [start:end] and  [start:end:step]

text = 'python'
#extracting first charcter 
print(text[0])
print(text[-6])
#extracting last character 
print(text[-1])
print(text[5])

#slicing 
date = "1016-09-20"
print(date[0:4]) 
print(date[:4])
#extract month
print(date[5:7])
#extract date 
print(date[8:])

#DATA CLEANSING 
#lstrip = to remove white spaces from left side use LSTRIP
#rstrip = to remove white spaces from right side use RSTRIP
#strip  = to remove both side use STRIP
#NOTE = this strip method wont be removing white spaces in medial onces it will remove only left and right 

text = " engineeroing".lstrip
print(text)

text = "engineerig ".rstrip
print(text)

text = " engineering ".strip
print(text)

text = "##123##".strip("#")
print(text)

text = "  engineering"
no_of_spaces = len(text) - len(text.strip())
is_clean = len(text) == len(text.strip())
print("the number of space:", no_of_spaces)
print("is it clean?", is_clean)


#CASE CONVERSION 
#upper = it will convert every letters in upper caase  
#lower = it will convert every letter in lower case 

text = "Python PRogramming"
print(text.upper())
print(text.lower())

search = "Email".lower().strip()
data = "email".lower().strip()
print(search == data)


#SEARCH
#startswith = it will search the starting value and show us the result in bool(TRUE AND FALSE)
#endswith = it will search the ending value and show us the result in bool(TRUE AND FALSE) 
#IN = its an operator and search the from any where and say the result in bool(TRUE AND FALSE)
#FIND = it will find the value and gives us the result but not in bool but in (integer EG = 5)

phone = "+91-123-434343"
print(phone.startswith("+91"))

email = "infind0909@gmail.com"
print(email.endswith("@gmail.com"))

print("@" in email)

phone1 = "+12-123-1234"
phone2 = "23-123-1223"
phone3 = "0012-123-1234"
print(phone1[phone1.find("-")+1:])
print(phone2[phone2.find("-")+1:])
print(phone3[phone3.find("-")+1:])


#VALIDATION 
#isalpha = to contain only character we can use isalpha show only in bool(TRUE OR FALSE)
#isnumeric = to contain only number we can use isnumeric only in bool(TRUE OR FALSE)
country = 'INDIA'
print(country.isalpha())

phone = '1234455'
print(phone.isnumeric())
#---------------------------------------------------------------------------------------------------------------------------------------------------

#NUMERIC VALUE 
#----BUILD IN FUNCTION--------
#INT = this are the number 
#FLOAT = it use to have decimal point 
#COMPLEX = read + imaginary (2 + 3J)
#TYPES = shows which type 

#------MATH OPERATORS-------
# +
# -
# *
# /
# //
# %
# **

#-------ROUNDING---------
# ABS() = 
# ROUND() = 
# MATH CEIL() = 
# MATH FLOOR() = 
# MATH TRUNC() =

#--------ADVANCE MATH-------
# MATH SQRT() =
# MATH SIN() =
# MATH COS() = 
# MATH LOG() =

#---------RANDOM------------
# MATH RANDOM() = 
# MATH RANDIT() =

#----------VALIDATION--------
# IS_INTEGER() =
# ISINSTANCE() =

#TYPES 
x = 5    #INT 
y = 3.3  #FLOST
z = 2 + 3j #COMPLEX

print(type(X))
print(type(y))
print(type(z))

X = 1
print(type(X))
x = 2
print(int(X))
print( x + 2)

x = 3
print(float(x))

x = 2
y = 3
print(complex(x + y))

#MATH OPERATORS 
print(3 + 5)
print(5 - 8)
print(4 * 3)
print(5 / 6)
print(7 // 2)
print(9 % 2)
print(2 ** 3)

#short cut
x = 2
x += 3
print(x)


#ROUNDING 
#measure the distance 
#ABS() = RETURN the absolute (non-negative) value of a number 
print(abs(2-10))

#rounding number 
#MATH.FLOOR() = rounds a number down to the floor (its not a built-in-function)
#MATH.ceil() = rounds a number up to thee ceiling 
#ROUND(X) = its a build in function rounds a number to the nearest whole number up or down depends on what's closer
#BANKERS ROUNDING = ties (like .5) go to the nearest even number 
#math.trunc(x) = cut off the decimal part and keeps the whole number (no rounding)
import math
price = 35.898599409859
print(round(price))
print(round(price,2))
print(math.floor(price))
print(math.ceil(price))
print(math.trunc(price))
print(int(price))

#RANDOM 
#RANDOM() = returns a random float between 0.0 and 1.0
#RANDINT() =gets a random whole number from start to end (both included) 

import random
print(random.random())
print(random.randint(1,7))

#VALIDATION
#IS_INTEGERS = CHECKS IS A FLOAT HAS NO DECIMAL PARTS (IS A WHOLE NUMBER) 
#ISINSTANCE  = 
X = 7.0
print(x.is_integer())

x = 7.1
print(x.is_integer())

x = 70
print(isinstance(x, int))

x = 1.3
print(isinstance(x, int))
#--------------------------------------------------------------------------------------------------------

#CONTROL FLOW = it is the logic you write to control how your code runs.
 # "should i run this part of the code?"
 # "should i skip it ?" 
 # "should i repeat it ?"

 # CONDITIONAL STATEMENT 
 # LOOP 

 #CONTROL FLOW STATEMEMT = (CONDITIONAL STATEMENT) make decision(if,else,elif)
 #CONTROL FLOW STATEMEMT = (LOOP) repeat task(types)=(for,while)
 #                         (Loop) repete task(centrol)=(break,pass,continue)

 #BOOLEN EXPRESSION = build question (conditions) pythin can evaluate as "yes" or "no" (true or false)
 #BOOL VALUES = (TRUE)(FALSE)
 #BOOL FUNCTIONS = bool(),any(),all(),isinstance()
 #bool comparision operators = (==),(!=),(<),(>),(>=),(<=)
 #bool LOGICAL OPERATORS = (and),(or),(not)
 #bool MEMBERSHIP OPERATORS = (in),(not in)
 #bool IDENTIFIER OPERATORS = (IS),(IS NOT)

#BOOL = TRUE = IF THE VALUE IS NON-EMPTY OR NON-ZERO
#       FALSE = IF THE VALUE IS EMPTY OR ZERO 
print(type(True))
print(type(False))
print(bool(123))
print(bool("hi"))
print(bool())
print(bool(0))
print(bool(""))

#ANY = return true if at least one value is true 
#all = return true if all values are true 

email = ""
phone = "010-393939"
username = ""
#allows registration
#if any feid is filled 
print(any([email,phone,username]))

#allows registration
#if all the feild is filled 
print(all([email,phone,username]))

#ISINSTANCE(values,types)
#checks if a values belongs to a certain data type 
print(isinstance(123,int))
print(isinstance(True, str))

#ENDSWITH(substring) = ckecks if the string ends with a specific word 
#STARTWITH(substring) = checks if the string start with a specific words
print("hello".endswith("o"))
print("hello".startswith("h"))


#COMPARISION OPERATORS 
# == 
print(10 ==10)

# !=
print(10 != 10)

# >
print(10 > 3)

# <
print(10 < 4)

# <= 
print(10 <= 4)

#string can be compared tool! = you can compare string into alphabitic.not just number 
print("a" < "b")

#chain comparative = check multiple condition in one line . just like math 
print( 4 < 3 < 6 )

#is age between 18 to 30
age = 20
print( 18 <= age <= 30)

#---------------------------------------------------------------------------------------------------

#LOGICAL OPERATORS (AND OR NOT) 
# used to combain multipal boolean expression
#AND  
print(3 > 1 and 5 > 1)
print( 3 > 5 and 3 < 5)

#OR
print(3 > 2 or 5 < 1)

#checking if the system is under pressure 
cpu_usage = 70
memory_usage = 90
print(cpu_usage > 90 or memory_usage > 90)

email = True 
password = False 
print(email and password)

#NOT = IT REVERSE THE TRUTH IT TURNS TRUE INTO FALSE AND FALSE INTO TRUE 
print(not 3 > 2)
print(not False)

name = "" 
print(not name)
print(not 0)

#control mixed condition 
#NOTE = "and" has the higher priority than "or"
#Without ( ): and goes first, so False and False is False, then True or False is True
#With ( ): True or False goes first and gives True, then True and False is False

#TASK = ALLOWS access only if the user logged in or they are guest but they must not banned 
is_logged_in = True
is_guest = False
is_banned = False

print(is_logged_in or is_guest and not is_banned )
print((is_logged_in or is_guest) and not is_banned )

#--------------------------------------------------------------------------------------------------------------------------------------------
#MEMBERSHIP & IDENTITY OPERATORS 
#MEMBERSHIP (IN) = check if a values inside another value
#           (NOT IN) = check if a vlues inside the other value and flip the result 
print("o" in "python")
print("o" not in "python")
print(3 [1,2,3]) 

domin = "gmail.com"
banned_domine = ["spam.com","fake.com","both.com"]
print(domin not in banned_domine)

#INENTITY OPERATORS (IS) = check if the two variable refer to the same object in memory  
#                   (IS NOT) =  check if the two variable refer to the same object in memory 
x = ['a','b','c']
y = ['a','b','c']
print(x == y)
print(x is y)

x = 10 
y = 10
print(x == y)
print(x is y)

email = None
print(email is not None and email != "")

#------------------------------------------------------------------------------------------------------------------------------
#CONDITIONAL STATEMENT 
#checkpoint that checks a condition  
#TRUE = runs the code 
#FALSE = skip it 

#IF (STANDALONE FUNCTION)
#DEFINE the first condition "if this is true, do this"- other wise do nothing 
score = 100
if score >= 90:
    print("A")
#INDENTATION = Adding spaces at the begning of a line to show that the line belongs to a code of block 
score = 100
if score >= 90:
    print("A")

#IF-ELSE (two-way decision)
#runs only if all previous conditions are false "if nothing was true, do this insted"
score = 19
if score >= 90:
    print("A")
else:
    print("F")

#IF-ELIF-ELSE (multipal condition)
#ASKS A FOLLOW-UP question only runs if previous condition were false "if the first wasn't true"
score = 19
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("F")

#IF-ELIF-ELIF-ELSE (branching)
score = 19
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

#IF-ELSE (nesting)
#if statement inside another if "if the first is true then ckeck the another"
score = 19
project = True
if score >= 90:
    if project:
        print("A+")
    else:
        print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")

#LOGICAL OPERATORS (connecting conditions)
#AND = returns true only if the both values are true 
#OR = returns true if at least one values is true 
score = 19
project = True
if score >= 90 and project:
    print("A+")
elif score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60 or project:
    print("D")
else:
    print("F")

#INDEPENDENT IFs
#each if is checked separately "all conditions are tested even if one is already true"
score = 50
project = True

if score >= 90:
    print("High score")
else:
    print("Low score")
if project:
    print("project is submited")
else:
    print("project is not submited")

#Inline if(Ternary)
score = 90
"A" if score >= 90 else "F"
print("A" if score >= 90 else "F")
grade = ("A" if score >= 90 else "B" if score >= 80 else "F")
print(grade)

#MATH CASE (special statements)
#case - math = evaluate aa value against multiple values runs the code of the first match

country = "united states"
if country == "united states":
    print("USA")
elif country == "India":
    print("IND")
elif country == "Egypt":
    print("EGP")
else:
    print("unknow country")

match country:
    case "united states":
        print("USA")
    case "India":
        print("IND")
    case "Egypt":
        print("EGP")
    case _:
        print("unknow country")

#---------------------------------------------------------------------------------------------------------------------------------------
#LOOPS IN PYTHON 
#control the flow of code = repeate a block of code over and over until a condition is met
#TWO LOOPS = (for , while)

#FOR LOOPS = GO THROUGH a group of iteam one by one to do something for each iteam 
#python iterator = an object thats lets you go through iteam one by one in a sequence 
#NOTE = remember whats done. know whats next 
for i in (1,2,3,4,5):
    print(f"Round: {1}")

iteams = (1,2,3,4,5)
for iteam in iteams:
    print(f"round: {iteam}")

#FOR LOOPS (sequence you can loop)
#sequence like = tuple(),list[],string"",range(start,stop,step),file,dictionary{}
for i in range(5):
    print(f"Round: {i}") 

for i in range(1,5):
    print(f"Round: {i}") 

for i in range(0,10,2):
    print(f"Round: {i}") 

#FOR LOOPS = real-world applications
# we use for loops to go through values and aggregate data like summing, counting, or average 
scores = [10,20,30,40,50]
Total = 0
for score in scores:
    Total += score 
    print("current total:",Total)
print("final Total:", Total)

#we can use for loops to transform data like cleaning data before processing 
files = [' Reports.csv', 'Data.csv', ' file.TXT']
for file in files:
    file = file.strip().lower().replace('.txt','.csv')
    print(f"Processing {file}")

#advance loop
#special loop statement = BREAK, CONTINUE, PASS
#BREAK = WHEN TO STOP?
#CONTINUE = WHEN TO SKIP?
#PASS = WHEN TO PASS?

#BREAK 
#it stops the loop immediatently (it jumps out and ends the loop right away)
names = ['ghouse', 'pasha', '', 'mohammed']
for name in names:
    if name == '':
        print("empty value detected")
        break
    print(f'name = {name}') 

#CONTINUE 
#it skeps one loop cycle without stopping the loop (skip this one and go next)
names = ['ghouse', 'pasha', '', 'mohammed']
for name in names:
    if name == '':
        print("empty value detected")
        continue
    print(f'name = {name}') 

#PASS
#it is a placeholder where nothing happens (for now..just keep going do nothing)
names = ['ghouse', 'pasha', '', 'mohammed']
for name in names:
    if name == '':
        pass #todo: handle empty value
    print(f'name = {name}') 

#BREAK VS CONTINUE 
#real - world application 

days = [ 'mon', 'sun', 'wed', 'tue']
for day in days:
    if day in ['sat', 'sun']:
        continue
    print(f"weekens: {day}")

#another clean formate 
days = [ 'mon', 'sun', 'wed', 'tue']
weekend = ['sat', 'sun']
for day in days:
    if day in weekend:
        continue
    print(f"weekens: {day}")

emails = [
    'data@gmail.com',
    'ghouse@outlook.com',
    'DROP TABLE USERS;',
    'pasha@gmail.com'
]
for email in emails:
    if ';' in email:
        print("SQL Injection: Hacked Attack")
        break
    print(f'processing Email: {email}')