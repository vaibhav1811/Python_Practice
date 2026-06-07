#To get a fibonacci series up to n terms

def fibonacci(num):
    a,b = 0,1

    if num <1:
        print("Null")
    elif num == 1 :
        print(a)
    elif num == 2 :
        print(b)
    else:
        print(a)
        print(b)
        for _ in range(num-2):
                c = a + b
                a,b = b,c
                print(c)
                
fibonacci(int(input("Enter a number: ")))   