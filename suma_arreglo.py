from multiprocessing import Process, Queue
import time, psutil, os

def suma_parcial(sublista, q):
    q.put(sum(sublista))

if __name__ == "__main__":
    arreglo = list(range(1, 50_000_001))  # 50 millones de números
    n_procesos = 4
    size = len(arreglo) // n_procesos

    procesos = []
    q = Queue()

    inicio = time.time()

    for i in range(n_procesos):
        sub = arreglo[i*size:(i+1)*size]
        p = Process(target=suma_parcial, args=(sub, q))
        procesos.append(p)
        p.start()

    for p in procesos:
        p.join()

    total = sum([q.get() for _ in range(n_procesos)])
    fin = time.time()

    proceso_actual = psutil.Process(os.getpid())
    memoria = proceso_actual.memory_info().rss / (1024*1024)
    cpu_times = proceso_actual.cpu_times()

    print("Suma total:", total)
    print(f"Tiempo de ejecución: {fin - inicio:.4f} segundos")
    print(f"Memoria usada: {memoria:.2f} MB")
    print(f"Tiempo en CPU (user): {cpu_times.user:.4f} s")
    print(f"Tiempo en CPU (system): {cpu_times.system:.4f} s")
