# Job 05 - Nombres premiers jusqu'à 1000

def is_prime(n):
    """Vérifie si un nombre est premier."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    # Vérifier les diviseurs impairs jusqu'à la racine carrée de n
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def primes_up_to(limit):
    """Retourne la liste des nombres premiers jusqu'à limit."""
    primes = []
    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)
    return primes

if __name__ == "__main__":
    # Afficher tous les nombres premiers jusqu'à 1000
    primes = primes_up_to(1000)
    for prime in primes:
        print(prime)
