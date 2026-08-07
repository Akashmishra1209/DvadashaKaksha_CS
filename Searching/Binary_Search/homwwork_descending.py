# Main Program
n = int(input("Enter The Size Of List: "))
lst = []
i = 0
while i <= n-1:
    lst.append(int(input("Enter The Element: ")))
    i = i + 1
key = int(input("Enter The Number To Search: "))

# Binary Search:
beg = 0
end = n-1
while beg<=end:
    mid = (beg+end)//2
    if lst[mid] == key:
        print("Element Found At Index:",mid)
        break
    elif key > lst[mid]: # Alter The Sign. For Ascending We Will Write < And For Descending We Will Write >
        end = mid - 1
    else:
        beg = mid + 1
else:
    print("Element Not Found")
