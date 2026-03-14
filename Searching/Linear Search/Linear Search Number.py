n=int(input("Enter the size of the list: "))
ar=[]
p=0
m=int(input("Enter the number to search in the list: "))
print("Enter the elements of the list: ")
for i in range(n):
    ar.append(int(input()))
if ar[i]==m:
    p=i
    print("Element found at position: ",p)
else:
    print("Element not found in the list")