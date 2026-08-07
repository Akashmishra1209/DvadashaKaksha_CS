hashTable = [None,None,None,None,None,None,None,None,None,None]
n = int(input("Enter The Size Of List: "))
if n >10:
    print("List Size Should Be 10 Or Lower")
else:
    for i in range(n):
        val = int(input("Enter The Element: "))
        idx = val % 10
        hashTable[idx] = val
print(hashTable)
key = int(input("Enter A Number To Search: "))
if hashTable[key%10] == key:
    print("Element Found At Index:",key%10)
else:
    print("Element Not Found")
      
