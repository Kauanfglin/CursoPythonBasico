#Trocar Valores entre duas variaveis
Var1 = 23
Var2 = 45
Var2,Var1 = Var1,Var2
print(Var1,Var2)
#operador condicional ternario
Menor = Var1 if Var1 < Var2 else Var2

#generator

valores = [1,2,3,4,5]
quadrados = (num**2 for num in valores)
print(list(quadrados))


#Funcao enumerate
Bebidas = ["agua","suco","refrigerante","cerveja"]
for index,bebida in enumerate(Bebidas):
    print(index,bebida)
    #saida 
    #0 agua
    #1 suco
    #2 refrigerante
    #3 cerveja
#gerenciamento de contexto com With

with open("arquivo.txt","w") as arquivo:
    arquivo.write("Ola Mundo")
    
