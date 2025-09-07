med_cause = input("enter y or n ")
att_short = int(input("enter the attendance"))
if med_cause == 'y':
    print("youre allowed")
else:
   if att_short >= 75:
    print("youre allowed")
   else:
    print("youre not allowed")
