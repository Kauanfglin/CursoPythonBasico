#ex1
T1, T2, T3, T4 = map(int, input().split())
print(T1 + T2 + T3 + T4 - 3)


#EX2
num = int(input())
res = hex(num)
print(res[:.2])

#Ex3
CA,CB = map(int, input().split())
Maior = max(CA,CB)
print(Maior)     

#Ex4
N = int(input())

for i in range(N):
    j1 = input() 
    j2 = input() 

    if j1 == "ataque" and j2 == "pedra":
        print("Jogador 1 venceu")
    elif j1 == "pedra" and j2 == "ataque":
        print("Jogador 2 venceu")
    elif j1 == "pedra" and j2 == "papel":
        print("Jogador 1 venceu")
    elif j1 == "papel" and j2 == "pedra":
        print("Jogador 2 venceu")
    elif j1 == "papel" and j2 == "ataque":
        print("Jogador 2 venceu")
    elif j1 == "ataque" and j2 == "papel":
        print("Jogador 1 venceu")
    elif j1 == "papel" and j2 == "papel":
        print("Ambos venceram")
    elif j1 == "pedra" and j2 == "pedra":
        print("Sem ganhador")
    elif j1 == "ataque" and j2 == "ataque":
        print("Aniquilacao mutua")

#Ex5
p, j1, j2, r, a = map(int, input().split())

if r == 1 and a == 1:
    print("Jogador 2 ganha!")
else:
    if r == 1 and a == 0:
        print("Jogador 1 ganha!")
    else:
        if r == 0 and a == 1:
            print("Jogador 1 ganha!")
        else:
            soma = j1 + j2
            if p == 1:
                if soma % 2 == 0:
                    print("Jogador 1 ganha!")
                else:
                    print("Jogador 2 ganha!")
            else:
                if soma % 2 == 0:
                    print("Jogador 2 ganha!")
                else:
                    print("Jogador 1 ganha!")
