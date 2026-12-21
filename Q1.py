username = input("Enter your name: ")
if len(username) < 5:
    print("Invalid username: Username minimam 5 characters requires")
elif username.strip() == " ":
    print("Invalid username: Username cannot contain empty spaces")
elif  username.lower() == "admin":
    print("Invalid username: Admin username is not allowed") 
else:
    print("valid username")     