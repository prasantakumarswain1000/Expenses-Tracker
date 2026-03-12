#expense tracker
expenses=[]
print("welcome to expense tracker: limit  your expenses")
while True:
    print("====menu====")
    print("1. add expense")
    print("2. view expenses")
    print("3.view total expenses")
    print("4. exit")
    choice=int(input("enter your choice "))
    if choice==1:
           date=input("enter date of expense (dd-mm-yyyy) ")
           category=input("enter category of expense (food, transport, entertainment, etc.) ")
           description=input("enter description of expense ")
           amount=float(input("enter amount of expense "))   
           


           expense={
                 "date":date,
                 "category":category,
                    "description":description,
                    "amount":amount
           }

           expenses.append(expense)
           print("expenses added successfully")
 
 #for option 2
    elif choice==2:
          if(len(expenses)==0):
                print("no expenses recorded yet")
          else:
                print("====that all expenses====")
                count=1
                for each in expenses:
                      print(f"{count}->date: {each['date']}, category: {each['category']}, description: {each['description']}, amount: {each['amount']}")
                      count+=1
#view total expenses
    elif choice==3:
      total=0
      for each in expenses:
            total+=each['amount']
      print(f"total expenses: ${total}")


#exit
    elif choice==4:
      print("thank you for using expense tracker")
    break
else:
      print("invalid choice, please try again"  )