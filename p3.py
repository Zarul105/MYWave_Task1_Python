def fibonacci_recursive(n, memo=None):
    if memo is None:
        memo = {0: 0, 1: 1}
    
    if n in memo:
        return memo[n]
    
    memo[n] = fibonacci_recursive(n - 1, memo) + fibonacci_recursive(n - 2, memo)
    return memo[n]

def generate_fibonacci_sequence(elements):
    if elements <= 0:
        return []
    memo = {0: 0, 1: 1}
    return [fibonacci_recursive(i, memo) for i in range(elements)]

if __name__ == "__main__":
    elements_to_generate = 10
    sequence = generate_fibonacci_sequence(elements_to_generate)
    print(", ".join(map(str, sequence)))