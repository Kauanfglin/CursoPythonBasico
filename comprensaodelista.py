#Sintaxe Geral de List Comprehension
#lista = [expressao for item in iteravel]
#Exemplo

#Se fosse com Map seria assim
def quadrado(num):
    Quad = num**2
    return Quad

numeros = [1, 2, 3, 4, 5]
quadrados = list(map(quadrado, numeros))
print(quadrados)

#Com List Comprehension
numeros = [1, 2, 3, 4, 5]
quadrados = [num**2 for num in numeros]
print(quadrados)

#Ex
ListaPares = []
for index in range(10):
    if index % 2 == 0:
        ListaPares.append(index)
print(ListaPares)

#Com lIST COMPREHENSION 
pares = [index for index in range(10) if index % 2 == 0]

#Contar Vogais num texto

ListadeVogais = []
palavra = int(input("Digite uma palavra: "))
for Vogais in palavra:
    if Vogais == 'a' or Vogais == 'e' or Vogais == 'i' or Vogais == 'o' or Vogais == 'u':
        ListadeVogais.append(Vogais)
#usando List Comprehsion

ListadeVogais = [vogais for vogais in palavra if vogais == 'a' or vogais == 'e' or vogais == 'i' or vogais == 'o' or vogais == 'u']


lista1 = [2, 4, 6, 8, 10]
lista2 = [1, 3, 5, 7, 9]
for index in range(len(lista1)):
    mulitplica = lista1[index] * lista2[index]
    print(mulitplica)

#Com list comprehsion
lista1 = [2, 4, 6, 8, 10]
lista2 = [1, 3, 5, 7, 9]
res = [lista1[index] * lista2[index] for index in range(len(lista1))]
print(res)