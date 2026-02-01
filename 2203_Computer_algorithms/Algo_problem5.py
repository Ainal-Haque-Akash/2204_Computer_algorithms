#A range will be given from 1 to 500. we have to find out how many prime and non-prime numbers are there in that range.
# A range will be given from 1 to 500.
# We have to find how many prime and non-prime numbers are in that range.

def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def count_primes_and_nonprimes(start, end):
    prime_count = 0
    non_prime_count = 0

    for number in range(start, end + 1):
        if is_prime(number):
            prime_count += 1
        else:
            non_prime_count += 1

    return prime_count, non_prime_count

start_range = 1
end_range = 500

primes, non_primes = count_primes_and_nonprimes(start_range, end_range)

print(f"Number of prime numbers between {start_range} and {end_range}: {primes}")
print(f"Number of non-prime numbers between {start_range} and {end_range}: {non_primes}")
