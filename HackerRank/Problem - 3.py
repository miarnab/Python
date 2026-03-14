n,m=input().split()
n=int(n)
m=int(m)
# Printing first half
for i in range(n//2):
    t=int((2*i)+1)
    print(('.|.'*t).center(m,'-'))
# Printing the middle
print(('WELCOME').center(m,'-'))
# Printing last half
for i in reversed(range(n//2)):
    t=int((2*i)+1)
    print(('.|.'*t).center(m,'-'))