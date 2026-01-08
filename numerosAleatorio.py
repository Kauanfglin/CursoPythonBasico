import random


for i in range(5):
    num = random.randint(1, 100)
    print(f"Número aleatório {i+1}: {num}")

for i in range(10):
    num = random.random()  # Gera um número float entre 0.0 e 1.0
    print(f"Número aleatório float {i+1}: {num:.4f}")#4 casas decimais

for i in range(5):
    num = random.uniform(1, 50)  # Gera um número float entre 1 e 50
    print(f"Número aleatório float entre 1 e 50 {i+1}: {num:.2f}")#2 casas decimais

for i in range(5):
    num  = random.choice(range(1, 101))  # Escolhe um número aleatório de uma lista
    print(f"Número aleatório escolhido da lista {i+1}: {num}")

for i in range(5):
    numeros = random.sample(range(1, 101), 5)  # Amostra de 5 números únicos entre 1 e 100
    print(f"Amostra de números aleatórios {i+1}: {numeros}")

L = [1, 2, 3, 4, 5]
random.shuffle(L)  # Embaralha a lista
print("Lista embaralhada:", L)
numEsc = random.choice(L)
print(f"Número aleatório escolhido da lista embaralhada: {numEsc}")
Amostragem = random.sample(L, 3)
print(f"Amostragem de 3 números da lista embaralhada: {Amostragem}")