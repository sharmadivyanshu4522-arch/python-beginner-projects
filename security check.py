print("for security check")
security = int(input("enter your security code :"))

if security == 5766:
  print("security check codition 2")
  department = input("enter your department :")
 #condition 2
  if department == "finance":
   print("check condition 3 ")
   accesslevel = int(input("enter your acess level :"))
 #condition 3
   if accesslevel >=5:
      print("access granted:welcome to meeting room") 
   else:
      print("insufficient access level")
    
  else :
    print("access denied department no allowed")
else:
 print("invalid security code") 

