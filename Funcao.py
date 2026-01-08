import math
def calcular_fatorial(n):
    if n == 0 or n ==1:
        return 1
    else:
        return n * calcular_fatorial(n-1)
    
Numero = int(input("Digite um número para calcular o fatorial: "))   
print(f"O fatorial de {Numero} é: {calcular_fatorial(Numero)}")

def verificar_primo(num):
    eh_primo = True
    if num<=1:
        return False
    else:
        for i in range(2,int(math.sqrt(num))+1):
            if num % i == 0:
                eh_primo = False
                break
        return eh_primo

ListadePrimos =[]    
Numero = int(input("Digite um número para verificar se é primo: "))
if verificar_primo(Numero):
    print(f"{Numero} é um número primo.")
    ListadePrimos.append(Numero)
else:   
    print(f"{Numero} não é um número primo.")    

print("Números primos encontrados até agora:", ListadePrimos)        