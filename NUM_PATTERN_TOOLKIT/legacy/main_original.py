import math

def check_even_odd(number):

    if number%2 ==0:
        print("Even number: ")
    else:
        print("Odd number: ")


def print_numbers(numbers):

    for i in range(1,numbers+1):
        print(i)

def calculate_sum(number):

    total = 0

    for i in range(1,number+1):
        total+=i

    return total

def calculate_factorial(number):

    ans = 1

    for i in range(1,number+1):
        ans*=i
        
    return ans

def is_prime(number):

    if number <= 1:
        return False
    
    for i in range(2,int(math.sqrt(number))+1):
        if number%i==0:
            return False

    return True


def multiplication_table(number):

    for i in range(1,11):
        print(f"{number}*{i}= {number*i} ")


def reverse_number(number):

    ans = 0

    while number>0:
        x = number%10
        ans = ans*10 + x
        number//=10

    return ans

def digit_count(number):

    ans = 0

    while number>0:
        ans = ans+1
        number/=10

    return ans

def is_armstrong(number):

    ans = 0
    num = number
    count = digit_count(number)

    while number>0:
        last_digit = number%10
        ans+= last_digit**count
        number//=  10

    return ans == num

def is_palindrome(number):

    reverse = reverse_number(number)
    return reverse == number

def fibonacci(number):

    a = 0
    b = 1

    for i in range(number):

            print(a)

            ans = a + b
            a = b
            b = ans
            print(ans)


def calculate_gcd(a,b):
    if b==0:
        return a 

    return calculate_gcd(b,a%b)


def calculate_lcm(a,b):

    return (a*b) // calculate_gcd(a,b)


def is_perfect(number):

    ans = 0

    for i in range(1,number):
        if number%i == 0:
            ans+= i

    return ans ==  number


def star_triangle(number):

    for i in range(number):
        for j in range(i+1):
            print("*",end="")
        print()


def inverted_star_triangle(number):

    for i in range(number):
        for j in range(i,number):
            print("*",end="")
        print()

def square(number):

    for i in range(number):
        for j in range(number):
            print("*",end="")
        print()

def number_triangle(number):

    for i in range(1,number+1):
        for j in range(1,i+1):
            print(j,end="")
        print()

def same_number_triangle(number):

    for i in range(1,number+1):
        for j in range(1,i+1):
            print(i,end="")
        print()

def reverse_number_triangle(number):

    for i in range(1,number+1):
        for j in range(1,number + 2-i):
            print(j,end="")
        print()


def binary_triangle(number):

    for i in range(1,number+1):
        num = int((i%2!=0))
        for j in range(i):
            print(num,end="")
            num = int(not num)
        print()


def number_pyramid(number):

    for i in  range(1,number+1):
        nst = i
        nsp = number-i
        for j in range(nsp):
            print(" ",end="")
        for k in range(nst):
            print(k+1,end="")
        print()

def star_pyramid(number):
    for i in range(1,number+1):
        nsp1 = number - i 
        nst = 2*i - 1
        for j in range(nsp1):
            print(" ",end="")
        for k in range(nst):
            print("*",end="")
        print()


def inverted_star_pyramid(number):
    for i in range(1,number+1):
        nsp = i-1
        nst = (2*number-1) -2*(i-1)
        for j in range(nsp):
            print(" ",end="")
        for k in range(nst):
            print("*",end="")
        print()


def diamond(number):
    star_pyramid(number)
    for i in range(1,number):
        nsp=i
        nst = (2*(number-1)-1) -2*(i-1)
        for j in range(nsp):
            print(" ",end="")
        for k in range(nst):
            print("*",end="")
        print()




def main():
    number = int(input("Enter the number: "))
    diamond(number)

if __name__ == "__main__":
    main()
