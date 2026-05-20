db={}
while True:
	print("\n1.Add | 2.View | 3.Search | 4.Delete | 5.Exit")
	ch = input ("Select:")
	
	if ch == '1':
		try:
			r = int(input("Roll:"))
			if r in db: print("exists")
			else: db[r] = {"Name":input("Name:"),"Age": int(input("Age:")),"grade": input("Grade:")}
		except ValueError: print("Invalid input")
		
	elif ch == '2':
		print("\n".join(f"Roll: {k} | Data: {v} " for k, v in db.items()))
		
	elif ch == '3' or ch == '4':
		
		try:
			r = int(input("roll:"))
			if ch == '3' : print(f"Found:{db[r]}" if r in db else "not found")
			if ch == '4' : print("Deleted" if db.pop(r,None) else "not found")
		except ValueError : print("invalid roll")
		
	elif ch == '5':
		break					