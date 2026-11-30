m=int(input())
if m<1 or m>12:
    exit()
match(m):
    case 2|3|4:
        print("Mua Xuan")
    case 5|6|7:
        print("Mua Ha")
    case 8|9|10:
        print("Mua Thu")
    case _:
        print("Mua Dong")