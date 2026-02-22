a = int(input("Input number of A: "))
b = int(input("Input number of B: "))
c = ""

while a > 0 or b > 0:
    if c[-2::] == "AA":
        if b > 0:
            c = c+"B"
            b = b-1
        else:
            print("error")
            break
    elif c[-2::] == "BB":
        if a > 0:
            c= c+"A"
            a= a-1
        else:
            print("error")
            break
    else:
        if a > b and a > 0:
            c= c+"A"
            a= a-1
        elif b > 0:
            c= c+"B"
            b =b-1
else:

    print("Output : " + c)