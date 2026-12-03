expenses =[]
while True:
	print("----------------personal experience tracker---------------------------");
	print("1.add expenses")
	print("2.view expenses")
	print("3.calulate total")
	print("4.exit")
	choice=input("enter choice:")
	if choice=="1":
		amount=float(input("enter amount:"))
		category=input("enter category")
		expense={
			"amount":amount,
			"category":category
		}
		expenses.append(expense)
		print("expense added successfully")
	if choice=="2":
		print("\nyour expenses")
		for expense in expenses:
			print(
					expense["category"],"_rs",
					expense["amount"]
			)
	elif choice=="3":
		total=0
		for expense in expenses:
			total=total+expenses["amount"]
			printf("Total Expenses:RS.",total)
	elif choice=="4":
		print("thank you for using expense tracker!")
		break
	else:
		print("invalid choice.try again.")
