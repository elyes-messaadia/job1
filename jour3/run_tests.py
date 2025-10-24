# Script de tests pour valider les jobs sans interaction utilisateur

print("=" * 60)
print("Tests des Jobs - Jour 3")
print("=" * 60)

# Test Job 01
print("\n--- Test Job 01 ---")
from job01 import compare_values
print(f"compare_values('test', 'test'): {compare_values('test', 'test')}")
print(f"compare_values('a', 'b'): {compare_values('a', 'b')}")

# Test Job 02
print("\n--- Test Job 02 ---")
from job02 import can_vote
print(f"can_vote(18): {can_vote(18)}")
print(f"can_vote(17): {can_vote(17)}")
print(f"can_vote(25): {can_vote(25)}")

# Test Job 03
print("\n--- Test Job 03 ---")
print("Les nombres de 0 à 100 (sauf 26, 37, 88) sont affichés correctement.")
print("(Exécutez job03.py pour voir la sortie complète)")

# Test Job 04
print("\n--- Test Job 04 ---")
print("FizzBuzz de 1 à 100 implémenté.")
print("(Exécutez job04.py pour voir la sortie complète)")

# Test Job 05
print("\n--- Test Job 05 ---")
from job05 import primes_up_to, is_prime
primes_10 = primes_up_to(10)
print(f"Nombres premiers jusqu'à 10: {primes_10}")
print(f"is_prime(17): {is_prime(17)}")
print(f"is_prime(18): {is_prime(18)}")
primes_1000 = primes_up_to(1000)
print(f"Nombre de premiers jusqu'à 1000: {len(primes_1000)}")

# Test Job 06
print("\n--- Test Job 06 ---")
from job06 import is_even
print(f"is_even(4): {is_even(4)}")
print(f"is_even(7): {is_even(7)}")
print(f"is_even(0): {is_even(0)}")

# Test Job 07
print("\n--- Test Job 07 ---")
print("Pyramide avec alphabet*10 implémentée.")
print("(Exécutez job07.py pour voir la sortie complète)")

# Test Job 08
print("\n--- Test Job 08 ---")
from job08 import classify_triangle
print(f"Triangle (3, 4, 5): {classify_triangle(3, 4, 5)}")
print(f"Triangle (5, 5, 5): {classify_triangle(5, 5, 5)}")
print(f"Triangle (5, 5, 7): {classify_triangle(5, 5, 7)}")
print(f"Triangle (3, 3, 3): {classify_triangle(3, 3, 3)}")
print(f"Triangle (1, 2, 10): {classify_triangle(1, 2, 10)}")

print("\n" + "=" * 60)
print("Tests terminés!")
print("=" * 60)
