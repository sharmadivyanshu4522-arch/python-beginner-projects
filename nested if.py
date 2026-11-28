print("check your eligibility")

age = int(input("Enter your age :"))

if age>=18:
    id_no = int(input("Enter your id_no :"))
    if id_no == 1733:
        print("welcomes you ")
    else: 
        print("incoorect id_no ")
else:
    print("you are underaged ")            