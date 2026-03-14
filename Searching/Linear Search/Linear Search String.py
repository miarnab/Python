n=int(input("Enter the size of the list: "))
ar=[]
b=input("Enter the element to be searched: ")
print("Enter the elements in the list:")
for i in range(n):
    ar.append(input())
if b in ar:
    print("Element found at position: ",ar.index(b))
else:
    print("Element not found in list")