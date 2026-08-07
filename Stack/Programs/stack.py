stack = list()

def push(e):
    top = len(stack)
    if top >=5:
        print("Condition Overflow")
    else:
        stack.append(e)
    print(stack)

def pop():
    if len(stack) ==0:
        print("Condition Underflow")
        return
    elem = stack.pop()
    print("Deleted: ",elem)
    print(stack)

def display():
    if len(stack) <=0:
        print("Empty Stack")
        return
    for elem in reversed(stack):
        print("|",elem,"|")

while True:
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        element = int(input("Enter the element: "))
        push(element)
    elif choice == 2:
        pop()
    elif choice == 3:
        display()
    elif choice == 4:
        break
    else:
        print("Invalid Choice")
