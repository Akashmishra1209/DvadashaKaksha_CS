# Linear Search Function
def linearSearch(lst,key):
    i = 0
    n = len(lst)
    while i<= n-1:
        if lst[i] == key:
            print("Element Found At Index:",i)
            break
        i = i +1 
    if i == n:
        print("Element Not Found")

# Top Level Statement
mylist = list()
num = int(input("Enter The Size Of List: "))
for i in range(num):
    mylist.append(int(input("Enter The Number: ")))
key_elem = int(input("Enter The Value To Search: "))
linearSearch(mylist,key_elem)
