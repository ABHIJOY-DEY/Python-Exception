S = input()
flag = True
T = 0
for i in S:
    if i not in "0123456789":
        flag = False
        print("Error: Input must contain digits only")
        break
    else:
        T = T+int(i)

if flag:
    print("Input:",S)
    print("Digit sum:",T)