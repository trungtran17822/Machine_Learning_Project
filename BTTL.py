# bt1
def checking_number(number):
    for i in range(2, 11):
        if number % i == 0:
            for j in range(2, 10):
                if i % j == 0:
                    print(j)
                return j


number = 100
result = checking_number(number)
print(result)