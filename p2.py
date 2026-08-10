def fizz_buzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return 'FizzBuzz'
    elif n % 3 == 0:
        return 'Fizz'
    elif n % 5 == 0:
        return 'Buzz'
    else:
        return str(n)

def generate_fizzbuzz_sequence(limit=100):
    return [fizz_buzz(i) for i in range(1, limit + 1)]

if __name__ == "__main__":
    result = generate_fizzbuzz_sequence(100)
    print(", ".join(result))