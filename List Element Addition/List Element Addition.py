n=int(input("Enter the number of elements in the list: "))
ar=[]
sum=0
print("Enter the elements in the list: ")
for i in range(n):
    ar.append(int(input()))
    sum=sum+ar[i]
print("The sum of the elements in the list is",sum)
