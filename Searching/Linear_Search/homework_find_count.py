"""
Write A Program To Find Repeatation Of An Element In A List
"""
count = 0
mylist = [10,20,30,40,50,50,60,50,63]
key = 50
i = 0
while i < len(mylist):
    if mylist[i] == key:
        count = count +1
    i = i + 1
if repeatation > 1:
    print("Element Found",count,"Times")
elif count == 1:
    print("Element Found One Time")
else:
    print("Element Not Found")
