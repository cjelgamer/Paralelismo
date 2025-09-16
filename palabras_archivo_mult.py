from multiprocessing import Process, Queue
import time, psutil, os

def contar_palabras(nombre_archivo, q):
    with open(nombre_archivo, "r") as f:
        texto = f.read()
    q.put((nombre_archivo, len(texto.split())))

if __name__ == "__main__":
    archivos = ["archivo1.txt", "archivo2.txt"]
    q = Queue()
    procesos = []

    inicio = time.time()

    for archivo in archivos:
        p = Process(target=contar_palabras, args=(archivo, q))
        procesos.append(p)
        p.start()

    for p in procesos:
        p.join()

    resultados = [q.get() for _ in archivos]
    total = sum(r[1] for r in resultados)

    fin = time.time()
    proceso_actual = psutil.Process(os.getpid())
    memoria = proceso_actual.memory_info().rss / (1024*1024)
    cpu = proceso_actual.cpu_percent(interval=1)

    for archivo, cantidad in resultados:
        print(f"{archivo}: {cantidad} palabras")

    print("Total de palabras:", total)
    print(f"Tiempo de ejecución: {fin - inicio:.4f} segundos")
    print(f"Memoria usada: {memoria:.2f} MB")
    print(f"Uso de CPU: {cpu}%")
