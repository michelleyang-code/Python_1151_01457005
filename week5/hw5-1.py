from functools import wraps

def memoize_decorator(func):
    cache = {}
    @wraps(func)#把func的命字複製給wrapper
    def wrapper(n):
        if n in cache:
            print(f"Cache hit for fibonacci({n})")
            return cache[n]
        result = func(n)
        print(f"Computed fibonacci({n}) = {result}")
        cache[n] = result
        return result
    return wrapper

@memoize_decorator
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

N = int(input())
ans = fibonacci(N)
print(f"Final Result: {ans}")