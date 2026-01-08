#Lambda Funcoes Anomimas - Funcoes sem nome
#Sintaxe: lambda argumentos: expressao

#Exemplo
dobra = lambda x: x * 2
print(dobra(5))  # Saída: 10
x = 10
print(dobra(x))  # Saída: 20

for index in range(5):
    print(dobra(index))  # Saída: 0, 2, 4, 6, 8

Ehpar = lambda x: x % 2 == 0
print(Ehpar(4))  # Saída: True
print(Ehpar(7))  # Saída: False

ConverteTemp = lambda c: (c * 9/5) + 32
print(ConverteTemp(0))    # Saída: 32.0  # Temperatura em Fahrenheit

#Map - Aplica uma funcao a todos os itens de um iteravel (lista, tupla, etc)
#Sintaxe: map(funcao, iteravel)
numeros = [1, 2, 3, 4, 5]
# map(Funcao, Iteravel)
dobrados = list(map(dobra, numeros)) # Aplica a funcao dobra a cada elemento da lista numeros
print(dobrados)  # Saída: [2, 4, 6, 8, 10]

numeros = [10, 20, 30, 40, 50]
multiplicados = map(lambda x: x* 3, numeros)  # Multiplica cada elemento por 3
print(list(multiplicados))  # Saída: [30, 60, 90, 120, 150]


listaPalavras = ["python", "java", "c++", "javascript"]
Maisculas  = list(map(lambda M: M.upper(), listaPalavras))  # Converte cada palavra para maiusculas
print(Maisculas)  # Saída: ['PYTHON', 'JAVA', 'C++', 'JAVASCRIPT']

#Filter - Filtra elementos de um iteravel com base em uma funcao condicional
#Sintaxe: filter(funcao, iteravel)
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
pares = list(filter(lambda x: x % 2 == 0, numeros))  # Filtra os numeros pares
print(pares)  # Saída: [2, 4, 6, 8, 10]


def impar(x):
    if x % 2 != 0:
        return True
    else:
        return False
    
numeros = [15, 22, 8, 19, 31, 42, 7]
impares = list(filter(impar, numeros))  # Filtra os numeros impares usando a funcao impar definida acima



##OBS E COMUM USAR O LAMBDA COM O MAP E O FILTER


#Reduce - Reduz um iteravel a um unico elemento com base em uma funcao
#Sintaxe: reduce(funcao, iteravel)
from functools import reduce
numeros = [1, 2, 3, 4, 5]
soma = reduce(lambda x, y: x + y, numeros)  # Soma todos os elementos da lista
print(soma)  # Saída: 15