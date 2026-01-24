def karatsuba(x, y):
    if x < 10 or y < 10:
        return x * y

    max_len = max(len(str(x)), len(str(y)))
    half_len = max_len // 2

    # split
    high1 = x // (10 ** half_len)
    low1 = x % (10 ** half_len)
    high2 = y // (10 ** half_len)
    low2 = y % (10 ** half_len)
    
    # Karatsuba's multiplications
    z0 = karatsuba(low1, low2)
    z1 = karatsuba((low1 + high1), (low2 + high2))
    z2 = karatsuba(high1, high2)

    # Combine the result
    result = z2 * (10 ** (2 * half_len)) + (z1 - z2 - z0) * (10 ** half_len) + z0

    return result



x = 5432
y = 1678
result = karatsuba(x, y)
print(f"{x} * {y} = {result}")