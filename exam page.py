print("for login page of register student")
Registration  = int(input("enter your registration no : "))
if Registration == 1221:
   print("go ahead")
   subject = input("enter you subject : ")
   if subject == "python":
    print("continue")
    password = int(input("enter your password :"))
    if password == 8888:
     print("login sucessfully:start your exam")
    else:
     print("wrong password") 
   else:
        
    print("subject not available")
else:
  print("registration failed")   