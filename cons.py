# Numbers Options

limit = 500
# Generate the primes (Primes that are 2 or 4k+1)
primes = [p for p in range(2, limit) if all(p % i for i in range(2, int(p**0.5) + 1))]
MY_LIST = [p for p in primes if p % 4 == 1 or p == 2]
MY_LIST.extend([25, 65])
MY_LIST.sort()
print(MY_LIST)