#Sets e uma colecao nao ordenada de itens unicos
#Criacao de um set
PlanetaAnimais = {"Terra", "Marte", "Venus"}
print(PlanetaAnimais)
#Adicionando um item ao set
PlanetaAnimais.add("Jupiter")
print(PlanetaAnimais)
#Removendo um item do set
PlanetaAnimais.remove("Marte")
print(PlanetaAnimais)
#Verificando se um item existe no set
if "Terra" in PlanetaAnimais:
    print("Terra esta no set de planetas.") 
else:
    print("Terra nao esta no set de planetas.") 
#Iterando sobre os itens do set
for planeta in PlanetaAnimais:
    print(planeta)
#Operacoes com sets
SetA = {1, 2, 3, 4, 5}
SetB = {3, 4, 5, 6, 7}
#Uniao
print(SetA.union(SetB))
#Interseccao                                                                    
print(SetA.intersection(SetB))
#Diferenca
print(SetA.difference(SetB))
#Diferenca simetrica
print(SetA.symmetric_difference(SetB))
#Tamanho do set
print(f"O set A tem {len(SetA)} itens.")
#Exercicio: Contador de frutas usando set
frutas = ["maçã", "banana", "laranja", "maçã", "banana", "maçã"]
frutas_unicas = set(frutas)
print(f"Número de frutas únicas: {len(frutas_unicas)}")
print(f"Frutas únicas: {frutas_unicas}")



frutas = ["maçã", "banana", "laranja", "maçã", "banana", "maçã"]
listaSemRepetidos = []
for index in range(len(frutas)):
    if frutas[index] in listaSemRepetidos:
        continue
    else:
        listaSemRepetidos.append(frutas[index])
print(f"Lista de frutas sem repetidos: {listaSemRepetidos}")

