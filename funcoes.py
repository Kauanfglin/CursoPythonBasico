#funcao e um bloco de codigo que so e executado quando chamado
import math
def MinhaFuncao():
    print("Executando minha função!")

def SomaDeDoisNumeros(a, b):
    return a + b

def calcular_fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * calcular_fatorial(n - 1)
    
def verificar_palindromo(palavra):
    if palavra == palavra[::-1]:
        return True
    else:
        return False

def encontrar_maior_numero(lista_numeros):
    Maior = lista_numeros[0]
    for Num in lista_numeros:
        if Num > Maior:
            Maior = Num
    return Maior

def gerar_numeros_pares(limite):
    ListaPares = []
    for i in range(2, limite + 1, 2):
        ListaPares.append(i)
    return ListaPares

def calcular_media(lista_numeros):
     Soma = 0
     Tamanho = len(lista_numeros)
     for index in lista_numeros:
          Soma+=index
     Media = Soma / Tamanho
     return Media
def verifica_primo(N):
     ehprimo = True
     if N <=1:
          ehprimo = False
     else:
          for index in range(int(math.sqrt(N))+1):
               if N % index ==0:
                    ehprimo = False
                    break
     return ehprimo


def imprimir_Quadrados(Lista):
    Quadradros = []
    for Index in Lista:
        Quadradros.append(Index ** 2)
    return Quadradros
Lista = [1, 2, 3, 4, 5]
print(imprimir_Quadrados(Lista))