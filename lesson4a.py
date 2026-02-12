# nested if
age=20
if age %2==0:
 age=float(input("enter your age"))
weight=float(input("enter weight"))
if age>=18:
    if weight>=50:
         
         print("you can donate")

    else:
         print("you cannot donate")

else:
       print("you are underage")