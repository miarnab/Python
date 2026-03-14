n=int(input())
arr=[]
for i in range(n):
    arr.append(input())
total_swaps=0
total_passes=0
for i in range(n-1):
    total_passes+=1
    swapped=False
    for j in range(n-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
            total_swaps+=1
            swapped=True
    if not swapped:
        break
print("Total Swaps:",total_swaps)
print("Total Passes:",total_passes)
print("Sorted Strings:")
print(*arr,sep='\n')