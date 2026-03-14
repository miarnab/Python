def bubblesortasc(ar,n):
    t=0
    for i in range(n):
        for j in range(n):
            if ar[i]<ar[j]:
                t=ar[i]
                ar[i]=ar[j]
                ar[j]=t
    return ar
n=int(input("Enter the number of elements: "))
ar=[]
print("Enter the elements of the list: ")
for i in range(n):
    ar.append(int(input()))
result=bubblesortasc(ar,n)
print("Sorted list: ")
for i in range(n):
    print(result[i])
