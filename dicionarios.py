#dicionarios
meu_dicionario = {
    "nome": "João",
    "idade": 30,
    "cidade": "Rio de Janeiro"
}
print(meu_dicionario)
#Acessando valores
print(meu_dicionario["nome"])
#Adicionando um novo par chave-valor
meu_dicionario["profissão"] = "Engenheiro"
print(meu_dicionario)
#Removendo um par chave-valor
del meu_dicionario["idade"]
print(meu_dicionario)

#Iterando sobre chaves e valores
for chave, valor in meu_dicionario.items():
    print(f"{chave}: {valor}")

#Verificando se uma chave existe
if "cidade" in meu_dicionario:
    print("A chave 'cidade' existe no dicionário.") 
else:
    print("A chave 'cidade' não existe no dicionário.")

#Tamanho do dicionário
print(f"O dicionário tem {len(meu_dicionario)} itens.")

#Exemplo de uso de dicionário para contar ocorrências
frutas = ["maçã", "banana", "laranja", "maçã", "banana", "maçã"]
contagem_frutas = {}
for fruta in frutas:
    if fruta in contagem_frutas:
        contagem_frutas[fruta] += 1
    else:
        contagem_frutas[fruta] = 1
print(contagem_frutas)

#Exemplo de uso de dicionário para mapear valores
dias_semana = {
    1: "Segunda-feira",
    2: "Terça-feira",
    3: "Quarta-feira",
    4: "Quinta-feira",
    5: "Sexta-feira",
    6: "Sábado",
    7: "Domingo"
}
print(dias_semana[4])
#Exercício: Tradutor simples
palavra = input()

tradutor = {
    "bom dia": "good morning",
    "boa noite": "good night"
}

if palavra in tradutor:
    print(tradutor[palavra])
else:
    print("palavra não cadastrada")

#Exercício: Contador de frutas


diconariofrutascontadas = {}

while True:
    frutasdigitadas = input()

    if frutasdigitadas == "fim":
        break

    if frutasdigitadas in diconariofrutascontadas:
        diconariofrutascontadas[frutasdigitadas] += 1
    else:
        diconariofrutascontadas[frutasdigitadas] = 1

print(diconariofrutascontadas)




nome = input()
preco = int(input())
qtd = int(input())

armazenadados = {
    nome: {
        "preco": preco,
        "qtd": qtd
    }
}

print(armazenadados[nome]["preco"])
#ex 

alunos = {}

while True:
    nome = input("Nome do aluno (ou 'fim' para parar): ")

    if nome == "fim":
        break

    nota = float(input("Nota do aluno: "))

    alunos[nome] = nota

# aluno com maior nota
maior_aluno = max(alunos, key=alunos.get)

print("\nAluno com maior nota:", maior_aluno)
print("Nota:", alunos[maior_aluno])



#ex Notaluno1 = float(input())
Notaluno2 = float(input())
Notaluno3 = float(input())

armasenadadosAlunos = {
    "Carlos": Notaluno1,
    "Maria": Notaluno2,
    "Kauan": Notaluno3,
}

maior_aluno = max(armasenadadosAlunos, key=armasenadadosAlunos.get)

print("Aluno com maior nota:", maior_aluno)
print("Nota:", armasenadadosAlunos[maior_aluno])
