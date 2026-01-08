import numpy as np
import Funcao as func
if __name__ == "__main__":
 #   func.funcao()

    num = int(input("Digite um número para calcular o fatorial usando módulo: "))
    print(f"O fatorial de {num} é: {func.calcular_fatorial(num)}")

L = np.array([1,2,3,4,5])
print("Array criado usando NumPy no módulo:", L)
for i in L:
        print(i)