# Input Taking
mylist = list()
size = int(input("Enter The Size Of List: "))

i = 0
while i<size:
     num = int(input("Enter The Number: "))
     mylist.append(num)
     i = i+1


# Linear Search
n = int(input("Enter The Number To Find: "))
j = 0
while j<len(mylist):
    if mylist[j] == n:
        print("Element Found At Index:",j,"Position:",j+1)
        break
    j = j+1
else:
    print("Element Not Found")
