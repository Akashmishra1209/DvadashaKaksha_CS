# ***************************************** Insert Methods **************************************************************
def insertFront(queue,element):
    if len(queue) >= 5:
        print("Condition Overflow")
    else:
        queue.insert(0,element)

def insertRear(queue,element):
    if len(queue) >= 5:
        print("Condition Overflow")
    else:
        queue.append(element)

# ***************************************** Delete Methods **************************************************************
def deleteFront(queue):
    if len(queue) <=0:
        print("Condition Underflow")
    else:
        deleted_element = queue.pop(0)
        print("Deleted Element:",deleted_element)
def deleteRear(queue):
    if len(queue) <=0:
        print("Condition Underflow")
    else:
        deleted_element = queue.pop()
        print("Deleted Element:",deleted_element)
# ************************************** Display Functions **************************************************************
def peek(queue):
    if len(queue) ==0:
        print("Empty Queue")
    else:
        print("Front:",queue[0])

def display(queue):
    if len(queue) == 0:
        print("Empty Queue")
    else:
        print(queue)
# ************************************** Top Level Statement ************************************************************
myqueue = list()
while True:
    print("\n ************************************ Double Ended Queue(Deque) ****************************************\n")
    print("1. Insert To Front")
    print("2. Insert To  Rear")
    print("3. Delete Front")
    print("4. Delete Rear")
    print("5. Peek")
    print("6. Display")
    print("7. Exit")

    choice = int(input("Enter Your Choice: "))
    if choice == 1:
        insertFront(myqueue,int(input("Enter A Number: ")))
        display(myqueue)
    elif choice == 2:
        insertRear(myqueue,int(input("Enter A Number: ")))
        display(myqueue)
    elif choice == 3:
        deleteFront(myqueue)
        display(myqueue)
    elif choice == 4:
        deleteRear(myqueue)
        display(myqueue)
    elif choice == 5:
        peek(myqueue)
    elif choice == 6:
        display(myqueue)
    elif choice ==7:
        print("\n************************************* Top Level Statement ******************************************\n")
        break
    else:
        print("Invalid Choice")
