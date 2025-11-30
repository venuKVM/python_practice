int_num = int(input("Enter a number: "))

def is_prime(num):
    if num  <= 1:
        print(num, "is not a prime number")
        return
    else:
        for i in range(2, int(num**0.5 + 1)):
            if num % i == 0:
                print(num, "is not a prime number")
                return
    print(num, "is a prime number")
is_prime(int_num)
