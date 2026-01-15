import random
import math
import matplotlib.pyplot as plt

# Primality Testing
def is_prime_small(n):
#Deterministic primality test for small numbers
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def is_prime(n, k=5):
#Miller-Rabin probabilistic primality test
    if n < 1000:
        return is_prime_small(n)
    if n % 2 == 0:
        return False

    #n-1 = (2^r)*d
    r, d = 0, n - 1
    while d % 2 == 0:
        d //= 2
        r += 1

    for _ in range(k):
        a = random.randrange(2, n - 1)
        x = pow(a, d, n) #x = (a^d) mod n
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = pow(x, 2, n) #x = (x^2) mod n
            if x == n - 1:
                break
        else:
            return False
    return True


# Cunningham Chain Generation
def generate_chain_first_kind(start_prime):
    
#Cunningham Chain of the first kind: P(i+1) = 2P(i) + 1
    if not is_prime(start_prime):
        return []
    chain = [start_prime]
    p = start_prime
    while True:
        next_p = 2 * p + 1
        if is_prime(next_p):
            chain.append(next_p)
            p = next_p
        else:
            break
    return chain

def generate_chain_second_kind(start_prime):
#Cunningham Chain of the second kind: P(i+1) = 2P(i) - 1
    if not is_prime(start_prime):
        return []
    chain = [start_prime]
    p = start_prime
    while True:
        next_p = 2 * p - 1
        if is_prime(next_p):
            chain.append(next_p)
            p = next_p
        else:
            break
    return chain


# Main Program
def main():
    print("Cunningham Chain Generator")
    
    # User input
    start_prime = int(input("Enter a starting prime number: "))
    chain_type = int(input("Enter chain type (1 = First Kind, 2 = Second Kind): "))

    # Validate input
    if not is_prime(start_prime):
        print("The starting number is not prime.")
        return
    if chain_type not in [1, 2]:
        print("Invalid chain type.")
        return

    # Generate chain
    if chain_type == 1:
        chain = generate_chain_first_kind(start_prime)
    else:
        chain = generate_chain_second_kind(start_prime)

    # Display results
    print("\nGenerated Cunningham Chain:")
    for p in chain:
        print(p)
    print("Chain length:", len(chain))

    # Visualization for numbers 1 to 37
    visualize = input("\nDo you want to see graphs for numbers 1 to 37? (y/n): ").lower()
    if visualize != 'y':
        return

    # Graph 1: Chain Lengths vs Numbers 1-37
    all_numbers = list(range(1, 38))
    first_lengths_full = [len(generate_chain_first_kind(n)) if is_prime(n) else 0 for n in all_numbers]
    second_lengths_full = [len(generate_chain_second_kind(n)) if is_prime(n) else 0 for n in all_numbers]

    plt.figure(figsize=(12,6))
    plt.plot(all_numbers, first_lengths_full, marker='o', label='First Kind')
    plt.plot(all_numbers, second_lengths_full, marker='s', label='Second Kind')
    plt.title("Cunningham Chain Lengths vs Numbers 1-37")
    plt.xlabel("Number")
    plt.ylabel("Chain Length")
    plt.xticks(all_numbers)  # show all numbers on x-axis
    plt.grid(True)
    plt.legend()
    plt.show()

    # Graph 2: Distribution of Chain Lengths (primes only)
    prime_numbers = [n for n in all_numbers if is_prime(n)]
    first_lengths_primes = [len(generate_chain_first_kind(n)) for n in prime_numbers]
    second_lengths_primes = [len(generate_chain_second_kind(n)) for n in prime_numbers]

    plt.figure(figsize=(10,6))
    plt.hist([first_lengths_primes, second_lengths_primes],
             bins=range(1, max(first_lengths_primes + second_lengths_primes) + 2),
             label=['First Kind', 'Second Kind'],
             align='left', rwidth=0.4)
    plt.title("Distribution of Cunningham Chain Lengths (Prime Starting Numbers 1-37)")
    plt.xlabel("Chain Length")
    plt.ylabel("Frequency")
    plt.xticks(range(1, max(first_lengths_primes + second_lengths_primes) + 1))
    plt.grid(axis='y')
    plt.legend()
    plt.show()

# Run program
main()
