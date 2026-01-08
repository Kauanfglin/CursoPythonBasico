import random

for cont_ex in range(1,6):
    print(f"Exercício {cont_ex}")
    for cont_perg in range(1,4):
        print(f"  Pergunta {cont_perg}")
        resposta = input("    Digite sua resposta: ")
        

#2 Exemplo
for A in range(1,6):
    print(f"Rodada {A}")
    for B in range(1,4):
        nummero = random.randint(1,10)
        tentativa = int(input(f"  Tentativa {B}: Adivinhe o número entre 1 e 10: "))
        if tentativa == nummero:
            print("    Parabéns! Você acertou!")
        else:
            print(f"    Errado! O número era {nummero}.")