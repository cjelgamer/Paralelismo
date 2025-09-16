import threading
import math
import time
import os

def factorial(n, resultados, idx):
    print(f"[Hilo {idx}] PID={os.getpid()} calculando {n}!")
    resultados[idx] = (n, math.factorial(n))

if __name__ == "__main__":
    numeros = [5, 10, 15, 20, 25, 30, 40 ,50,100,200]  # se pueden agregar más para probar
    resultados = [0] * len(numeros)
    hilos = []

    inicio = time.time()

    for i, n in enumerate(numeros):
        t = threading.Thread(target=factorial, args=(n, resultados, i))
        hilos.append(t)
        t.start()

    for t in hilos:
        t.join()

    fin = time.time()

    for n, res in resultados:
        print(f"{n}! = {res}")

    print(f"Tiempo de ejecución total: {fin - inicio:.4f} segundos")
