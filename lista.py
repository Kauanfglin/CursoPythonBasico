#lista representa uma sequencia de valores
#sintaxe nome_da_lista = [valor1, valor2, valor3, ...]
notas = [8.5, 7.0, 9.0, 6.5]
soma = 0
for nota in notas:
    soma+=notas
print(soma)

#Sum ele faz a soma dos valores de uma lista
notas_matematica = [8.5, 7.0, 9.0, 6.5]
notas_portugues = [7.5, 8.0, 6.0, 9.0]
soma_matematica = sum(notas_matematica)
soma_portugues = sum(notas_portugues)
soma_total = soma_matematica + soma_portugues
print(soma_total)
soma = notas_matematica[0] + notas_portugues[0]
print(soma)
media = soma_total / (len(notas_matematica) + len(notas_portugues))
print(media)
Separacao = notas_matematica[0:2] #fatiamento
print(Separacao)
print(sorted(notas_matematica)) #ordena a lista
print(notas_matematica) #lista original permanece inalterada
print(min(notas_portugues)) #menor valor da lista
print(max(notas_portugues)) #maior valor da lista
print(notas_matematica,reversed = True) #ordem reversa
notas_matematica.append(10.0) #adiciona um valor no final da lista
print(notas_matematica)
notas_matematica.insert(1, 8.0) #adiciona um valor na posição 1 da lista
print(notas_matematica)
notas_matematica.remove(8.0) #remove um valor da lista
print(notas_matematica)
notas_matematica.pop() #remove o ultimo valor da lista
print(notas_matematica)
print(77 in notas_matematica) #verifica se o valor 77 esta na lista
#ex
num = 5
bebidas = []

for index in range(num):
    bebida = input()
    bebidas.append(bebida)

for b in sorted(bebidas, key=str.lower):
    print(b)

