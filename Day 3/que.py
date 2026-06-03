l = []

while True:
    print("""
          1. Add Element
          2. Remove Element
          3. Display first three elements
          4. Display last three elements
          5. Print
          6. Exit""")
    ch = input("Enter your choice: ")

    if ch == "1":
        e = input("Enter an element to add ")
        l.append(e)
    elif ch == "2":
        if not l:
            print("list is empty")
        else:
            removed = l.pop(0)
    elif ch == "3":
        print(l[:3])
    elif ch == "4":
        print(l[-3:])
    elif ch == "5":
        print(l)
    elif ch == "6":
        break
    else:
        print("Invalid choice")
