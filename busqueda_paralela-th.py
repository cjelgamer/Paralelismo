import threading
import time
import os

def buscar(sublista, objetivo, encontrado, lock, idx):
    print(f"[Hilo {idx}] PID={os.getpid()} iniciando búsqueda en sublista de {len(sublista)} elementos")
    for num in sublista:
        with lock:
            if encontrado[0]:
                return
        if num == objetivo:
            with lock:
                encontrado[0] = True
            print(f"[Hilo {idx}] Número {objetivo} encontrado ✅")
            return

if __name__ == "__main__":
    arreglo = list(range(1, 1_000_001))  
    objetivo = 999_999
    n_hilos = 4
    size = len(arreglo) // n_hilos

    encontrado = [False]
    lock = threading.Lock()
    hilos = []

    inicio = time.time()

    for i in range(n_hilos):
        sub = arreglo[i*size:(i+1)*size]
        t = threading.Thread(target=buscar, args=(sub, objetivo, encontrado, lock, i))
        hilos.append(t)
        t.start()

    for t in hilos:
        t.join()

    fin = time.time()

    print("Número encontrado:", encontrado[0])
    print(f"Tiempo de ejecución total: {fin - inicio:.4f} segundos")
