import threading
import time

def multiplicar_fila(A, B, fila, resultado):
    n = len(B[0])
    print(f"[Hilo {threading.current_thread().name}] Procesando fila {fila}")
    resultado[fila] = [sum(A[fila][k] * B[k][j] for k in range(len(B))) for j in range(n)]

def multiplicar_matrices_con_hilos(A, B):
    n_filas = len(A)
    resultado = [None] * n_filas
    hilos = []

    inicio = time.time()

    for i in range(n_filas):
        t = threading.Thread(target=multiplicar_fila, args=(A, B, i, resultado), name=f"Fila-{i}")
        hilos.append(t)
        t.start()

    for t in hilos:
        t.join()

    fin = time.time()
    print(f"\n⏱ Tiempo con hilos: {fin - inicio:.6f} segundos")
    return resultado

def multiplicar_matrices_secuencial(A, B):
    n_filas = len(A)
    n_cols = len(B[0])
    resultado = [[0] * n_cols for _ in range(n_filas)]

    inicio = time.time()
    for i in range(n_filas):
        for j in range(n_cols):
            resultado[i][j] = sum(A[i][k] * B[k][j] for k in range(len(B)))
    fin = time.time()
    print(f"⏱ Tiempo secuencial: {fin - inicio:.6f} segundos")
    return resultado

if __name__ == "__main__":
    A = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    B = [[9, 8, 7], [6, 5, 4], [3, 2, 1]]

    print("=== Multiplicación con hilos ===")
    resultado_hilos = multiplicar_matrices_con_hilos(A, B)
    print("Resultado con hilos:", resultado_hilos)

    print("\n=== Multiplicación secuencial ===")
    resultado_secuencial = multiplicar_matrices_secuencial(A, B)
    print("Resultado secuencial:", resultado_secuencial)
