nome = 'João'
print(nome.upper()) #converte para maiusculo
print(nome.lower()) #converte para minusculo
print(nome.capitalize()) #primeira letra maiuscula
print(nome.title()) #primeira letra de cada palavra maiuscula
print(nome.strip()) #remove espacos em branco no inicio e no fim
print(nome.replace('ã', 'a')) #substitui caracteres
print(nome.split('o')) #divide a string em uma lista
print('-'.join(['João', 'Maria', 'Pedro'])) #une elementos de uma lista em uma string
print(nome.find('ã')) #retorna o indice do primeiro caractere encontrado
print(nome.count('o')) #conta quantas vezes um caractere aparece
print(nome.startswith('J')) #verifica se a string começa com o caractere
print(nome.endswith('o')) #verifica se a string termina com o caractere
frase = 'Python é uma linguagem de programação poderosa.'
print(frase[0:6]) #fatiamento da string
print(frase[::-1]) #inverte a string
print(len(frase)) #tamanho da string
#ex
texto = input("Digite uma frase: ")
vogais ='aeiouAEIOU'
contador = 0
for txt in texto:
    if txt in vogais:
        contador += 1
print(f"O texto possui {contador} vogais.")
#ex2
palavra = input("Digite uma palavra: ")
if palavra == palavra[::-1]:
    print("A palavra é um palíndromo.")
else:
    print("A palavra não é um palíndromo.")
#ex3
frase2 = input("Digite uma frase: ")
palavra_busca = input("Digite a palavra que deseja buscar na frase: ")
if frase2.lower().find(palavra_busca.lower()) != -1:
    print("A palavra foi encontrada na frase.")
else:
    print("A palavra não foi encontrada na frase.")



#ex4
frase3 = input("Digite uma frase: ")
palavra_substituir = input("Digite a palavra que deseja substituir: ")
palavra_nova = input("Digite a nova palavra: ")
frase3 = frase3.replace(palavra_substituir, palavra_nova)
print(frase3)
#ex5
frase4 = input("Digite uma frase: ")
palavras = frase4.split()
palavras.reverse()
frase4 = ' '.join(palavras)
print(frase4)



#ex6

frase5 = input("Digite uma frase: ")
palavra = frase5.split()
palavra_maior = max(palavra, key=len)
print(f"A maior palavra da frase é: {palavra_maior}")


#ex7
frase6 = input("Digite uma frase: ")
if frase6.isupper():
    print("A frase está toda em maiúsculo.")
else:
    print("A frase não está toda em maiúsculo.")


#ex8
frase7 = input("Digite uma frase: ")
if frase7.startswith('A'):
    print("A frase começa com a letra A.")
else:
    print("A frase não começa com a letra A.")  