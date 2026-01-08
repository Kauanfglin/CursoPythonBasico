#Escolpo Global e Local
#Global - Variavel declarada fora de qualquer funcao, pode ser acessada em qualquer parte do codigo
#Local - Variavel declarada dentro de uma funcao, so pode ser acessada dentro dessa funcao
VariavelGlobal = "Eu sou uma variável global!"
print(VariavelGlobal)
def MinhaFuncaoEscopo():
    VariavelLocal = "Eu sou uma variável local!"
    print(VariavelLocal)

MinhaFuncaoEscopo()
#Tentando acessar a variavel local fora da funcao gera um erro
# print(VariavelLocal) # Descomente esta linha para ver o erro
#Modificando variaveis globais dentro de funcoes
Contador = 0
def IncrementarContador():
    global Contador  # Indica que queremos usar a variavel global
    Contador += 1
    print("Contador dentro da função:", Contador)

IncrementarContador()
print("Contador fora da função:", Contador)

#ex

ListadeAnimais = ["Cachorro", "Gato", "Pássaro"]
for Animal in ListadeAnimais:
    print("Animal:", Animal)

 #Modificar a lista
def AdicionarAnimal(NovoAnimal):    
    if NovoAnimal not in ListadeAnimais:
        ListadeAnimais.append(NovoAnimal)