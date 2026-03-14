n=int(input("Enter the size of the list: "))
ar=[]
t=0
print("Enter the numbers in the list: ")
for i in range(n):
    ar.append(int(input()))
for i in range(n):
    for j in range(n):
        if ar[i]<ar[j]:
            t=ar[i]
            ar[i]=ar[j]
            ar[j]=t
print("The list after sorting: ")
for i in range(n):
    print(ar[i])