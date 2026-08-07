def bubbleSort(p):
    n = len(p)
    print("Unsorted List:",p)
    for i in range(n-1):
        print("Round:",i+1)
        print("\t",p)
        for j in range(n-i-1):
            if p[j]>p[j+1]:
                p[j],p[j+1] = p[j+1],p[j]
                print("\t",p)
    print("Sorted List:",p)

p = list()
n = int(input("Number Of Elements: "))
for i in range(n):
    p.append(int(input("Enter The Number: ")))
bubbleSort(p)
