n = int(input())
if n<=0:
    print("Error: Cannot compute average of an empty list")
else:
    L = list(map(int,input().split()))
    print("Average:",sum(L)/len(L))
    print("Min:",min(L))
    print("Max:",max(L))