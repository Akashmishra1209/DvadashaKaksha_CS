def enqueue(queue,element):
    if len(queue) >=5:
        print("Condition Overflow")
    else:
        queue.append(element)

def dequeue(queue):
    if len(queue) <= 0:
        print("Condition Underflow")
    else:
        deleted_element = queue.pop(0)
        print("Deleted: ",deleted_element)

def peek(queue):
    if len(queue) == 0:
        print("Empty Queue")
    else:
        print("Front :",queue[0])

def display(queue):
    if len(queue) == 0:
        print("Empty Queue")
    else:
        print(queue)

# Top Level Statement

myqueue  = list()

while True:
    print("\n***** Queue Implementation ******\n")
    print("1. Add Element")
    print("2. Remove Element")
    print("3. Peek")
    print("4. Display")
    print("5. Exit")
    choice = int(input("Enter Your Choice: "))
    if choice == 1:
        enqueue(myqueue,int(input("Enter A Number: ")))
    elif choice == 2:
        dequeue(myqueue)
    elif choice == 3:
        peek(myqueue)
    elif choice == 4:
        display(myqueue)
    elif choice == 5:
        break
    else:
        print("Invalid Choice")
