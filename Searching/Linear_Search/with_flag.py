# Linear Search Function
def linearSearch(lst,key):
    i = 0
    n = len(lst)
    flag  = 0
    while i<= n-1:  # Can Also Be Written As i < n
        if lst[i] == key:
            flag = 1
            break
        i = i +1 
    if flag == 1:
        print("Element Found At Index:",i)
    else:
        print("Element Not Found")

# Top Level Statement
mylist = list()
num = int(input("Enter The Size Of List: "))
for i in range(num):
    mylist.append(int(input("Enter The Number: ")))
key_elem = int(input("Enter The Value To Search: "))
linearSearch(mylist,key_elem)
