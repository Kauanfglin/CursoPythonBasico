#tuplas sao imutaveis
tupla1 = (1, 2, 3, 4, 5)
print(tupla1)
print(len(tupla1)) #tamanho da tupla
print(tupla1[0]) #acessar elemento da tupla
print(tupla1[-1]) #acessar o ultimo elemento da tupla
tupla1.count(3) #conta quantas vezes o valor 3 aparece na tupla
print(tupla1.index(4)) #retorna o indice do valor 4 na tupla
tupla2 = ('a', 'b', 'c')
tupla3 = tupla1 + tupla2 #concatena tuplas
print(tupla3)
tupla4 = tupla1 * 2 #repete a tupla
print(tupla4)
for elemento in tupla1:
    print(elemento)
#desempacotamento de tuplas
tupla5 = (10, 20, 30)
a, b, c = tupla5
print(a)
print(b)
print(c)
#tuplas aninhadas
tupla_aninhada = ((1, 2), (3, 4), (5, 6))
print(tupla_aninhada[1][0]) #acessar elemento da tupla aninhada 
#ex
ponto = (3, 4)
x, y = ponto
print(x)
print(y)    
#ex2
coordenadas = [(1, 2), (3, 4), (5, 6)]
for x, y in coordenadas:
    print(f"x: {x}, y: {y}")

coordenadas.sort() #ordena a lista de tuplas pelo primeiro elemento
print(coordenadas[0:2]) #fatiamento da lista de tuplas


cordMod = list(coordenadas) #converte tupla para lista
cordMod.append((7,8)) #adiciona nova tupla na lista
coordenadas = tuple(cordMod) #converte lista para tupla