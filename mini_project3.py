Mail = input("Mail: ")
#clean the string 
Mail = Mail.strip()
#email must not be empty 
if Mail == "":
    print("Email cannot be emoty.")
#email must contain a '.' and '@'
elif not('.' in Mail and '@' in Mail):
    print("email must contain a '.' and '@'")
#email must contain excatily one '@' symbol
elif Mail.count('@') != 1:
    print("email must contain excatily one '@' symbol")
#email must end with '.com','.org', or '.net'
elif not(Mail.endswith(('.com', '.org', '.net' ))):
    print("email must end with '.com','.org', or '.net'")
#email must not be longer then 254 characters
elif len(Mail) > 254:
    print("email must not be longer then 254 characters")
#email must start and end with a letter or digits
elif not(Mail[0].isalnum() and Mail[-1].isalnum()):
    print("email must start and end with a letter or digits")
else:
    print("Email is valid.")


#-------------------------------------------------------------------------
Mail = input("mail: ")
mail_valid = True
password_valid = True

#clean the string 
Mail = Mail.strip()

#email must not be empty 
if Mail == "":
    print("Email cannot be empty.")
    mail_valid = False

#email must contain a '.' and '@'
if not('.' in Mail and '@' in Mail):
    print("email must contain a '.' and '@'")
    mail_valid = False

#email must contain excatily one '@' symbol
if Mail.count('@') != 1:
    print("email must contain exactly one '@' symbol")
    mail_valid = False

#email must end with '.com','.org', or '.net'
if not(Mail.endswith(('.com', '.org', '.net' ))):
    print("email must end with '.com','.org', or '.net'")
    mail_valid = False

#email must not be longer then 254 characters
if len(Mail) > 254:
    print("email must not be longer than 254 characters")
    mail_valid = False

#email must start and end with a letter or digits
if Mail == "" or not (Mail[0].isalnum() and Mail[-1].isalnum()):
    print("email must start and end with a letter or digits")
    mail_valid = False
if mail_valid:
    print("Email is valid.")

password = input("Password:  ")
password = password.strip()

#password must not be empty
if password == "":
    print("password must not be empty")
    password_valid = False

#must be at least 8 characters
if len(password) < 8:
    print("must be at least 8 characters")
    password_valid = False

#password must include atleat 1 uppercase
if password.lower() == password:
    print("password must include at least 1 uppercase")
    password_valid = False

#password must include atleast 1 lowercase
if password.upper() == password:
    print("password must include at least 1 lowercase")
    password_valid = False

#must not be same as the email 
if password.lower() == Mail.lower():
    print("must not be same as the email")
    password_valid = False

#must start and end with a letter or digits 
if password == "" or not(password[0].isalnum() and password[-1].isalnum()):
    print("must start and end with a letter or digits")
    password_valid = False
if password_valid:
    print("password is valid.")
if mail_valid and password_valid:
    print("signup successful")
else:
    print("signup failed")
    
    
    
