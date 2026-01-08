#for item in sequence:
# para cada item dentro de Frutas,guarde o item na variável fruta e execute o bloco de código indentado
Frutas = ["Maca", "banana", "Cereja"]
for fruta in Frutas:
    print(fruta)


#Somando números em uma lista usando for
N = int(input("Digite o número de elementos na lista: "))
N = int(N)#Converte a entrada para inteiro
for i in range(N):#Itera de 0 até N-1
    Num = int(input(f"Digite o número {i+1}: "))#Solicita o número ao usuário
    Soma = 0
    Soma +=Num#Adiciona o número à soma
    print(f"A soma dos números é: {Soma}")#Exibe a soma total


#Iterando sobre uma string
Palavra = input("Digite uma palavra: ")
for letra in Palavra:
    print(letra)

#Percorrendo uma palavra e mostrando os Indexes

Palavra = input("Digite uma palavra: ")
for index in range(len(Palavra)):
    print(f"Index: {index}, Letra: {Palavra[index]}")

#Iterando sobre um dicionário
Dados = {
    'Nome': 'Ana',
    'Idade': 28,
    'Cidade': 'São Paulo'
}
for chave in Dados:
    print(f"{chave}: {Dados[chave]}")

 #Testando com alguns ex abaixo.......


lista = [10, 20, 30, 40, 50]
for valor in lista:
    print(f"Valor atual: {valor}")


for i in range(len(lista)):
    print(f"Index: {i}, Valor: {lista[i]}")
 


for num in range(1, 11):
    print(num)


nome = input("Digite seu nome: ")

for name in range(len(nome)):
    print(f"Index: {name}, Letra: {nome[name]}")
    #range(inicial,final,incremento)

word = ['H', 'e', 'l', 'l', 'o']
for palavra in word:
    if palavra == 'l':
        continue #finaliza a iteração atual e passa para a próxima
    print(palavra)