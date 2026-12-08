n = int(input())
L = list(map(int,input().split()))
A = int(input())

if A<len(L):
    print("Element:",L[A])
    print("Length:",len(L))
    print("Sum:",sum(L))
else:
    print("Error: Index out of range")