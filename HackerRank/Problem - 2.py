s=input()
upper_case_list=[]
lower_case_list=[]
odd_list=[]
even_list=[]
item=0
for item in s:
    if item.isupper():
        upper_case_list.append(item)
    elif item.islower():
        lower_case_list.append(item)
    elif item.isnumeric():
        item=int(item)
        if item%2==0:
            even_list.append(str(item))
        else:
            odd_list.append(str(item))
print(''.join(sorted(lower_case_list))+''.join(sorted(upper_case_list))+''.join(sorted(odd_list))+''.join(sorted(even_list)))