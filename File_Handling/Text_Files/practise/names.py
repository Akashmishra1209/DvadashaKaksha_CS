file = open("names.txt","r+")
content = file.read()
names = content.split("\n")

def printNames():
    for name in names:
        print(name.title())


def addName(name):
    if name in names:
        print("The name is already taken.")
        return
    file.write(name+"\n")
    names.append(name)

def updateName(old_name,new_name):
    if old_name not in names:
        print("The name is not in file.")
        return
    name_index = names.index(old_name)
    names[name_index] = new_name
    file.seek(0)
    file.truncate()
    file.write("\n".join(names))
updateName("Guji","Bhuji")

def deleteName(name):
    if name not in names:
        print("The name is not in the file")
        return
    name_index = names.index(name)
    names.pop(name_index)




while True:
    print("1. Add A Name")
    print("2. Update A Name")
    print("3. Delete A Name")
    print("4. Print Names")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice ==1:
        addName(input("Enter A Name: "))
    elif choice == 2:
        updateName(input("Enter Old Name: "),input("Enter New Name: "))
    elif choice == 3:
        deleteName(input("Enter The Name: "))
    elif choice == 4:
        printNames()
    elif choice == 5:
        break
    else:
        print("Invalid Choice")

file.close()
