import random
import time
import matplotlib.pyplot as plt
from colorama import Fore, init

init(autoreset=True)


def randomized_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot_index = random.randint(0, len(arr) - 1)
    pivot = arr[pivot_index]
    
    left = []
    middle = []
    right = []
    
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)
            
    return randomized_quick_sort(left) + middle + randomized_quick_sort(right)

#Deterministic QuickSort
def deterministic_quick_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mijloc = len(arr) // 2
    pivot = arr[mijloc]
    
    left = []
    middle = []
    right = []
    
    for x in arr:
        if x < pivot:
            left.append(x)
        elif x == pivot:
            middle.append(x)
        else:
            right.append(x)
            
    return deterministic_quick_sort(left) + middle + deterministic_quick_sort(right)

def masoara_timpul(functie_sortare, arr_original):
    timp_total = 0
    repetari = 5
    
    for _ in range(repetari):
        lista_de_test = arr_original.copy()
        
        start = time.time()
        functie_sortare(lista_de_test)
        sfarsit = time.time()
        
        timp_total = timp_total + (sfarsit - start)
        
    return timp_total / repetari

# 4. Pregatirea datelor de test
dimensiuni = [10000, 50000, 100000, 500000] # Dimensiunile cerute
rezultate_random = []
rezultate_detemimistic = []

print(Fore.MAGENTA + "Incepe comparatia algoritmilor...\n")

for n in dimensiuni:
    lista_test = []
    for i in range(n):
        lista_test.append(random.randint(0, 1000000))
        
    t_random = masoara_timpul(randomized_quick_sort, lista_test)
    t_det = masoara_timpul(deterministic_quick_sort, lista_test)
    
    rezultate_random.append(t_random)
    rezultate_detemimistic.append(t_det)
    
    print(Fore.YELLOW + f"Dimensiune lista: {n}")
    print(Fore.GREEN + f"   Randomized QuickSort: {t_random:.4f} secunde")
    print(Fore.CYAN + f"   Deterministic QuickSort: {t_det:.4f} secunde")
    print("-" * 40)

plt.figure(figsize=(10, 6))
plt.plot(dimensiuni, rezultate_random, label="QuickSort Randomizat", marker="o", color="green")
plt.plot(dimensiuni, rezultate_detemimistic, label="QuickSort Deterministic", marker="s", color="blue")

plt.xlabel("Dimensiunea listei (numar de elemente)")
plt.ylabel("Timp mediu de executie (secunde)")
plt.title("Comparatie intre variatiile QuickSort")
plt.legend()
plt.grid(True)
plt.show()