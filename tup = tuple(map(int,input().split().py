tup = tuple(map(int,input().split()))
N = int(input())

if N<len(tup):
    print("Element:",tup[N])
    print("Tuple length:",len(tup))
    
else:
    print("Error: Index out of range")

print("Access attempted")