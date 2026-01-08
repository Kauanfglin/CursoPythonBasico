#Contando de 1 a 10 usando while
num = 1
while(num <=10):
    print(num)
    num+=1


#Solicitando nome do usuário até que ele decida sair
user = None

while True:
    user = input("Digite seu nome, ou X para sair: ")
    
    if user.upper() == 'X':
        break
    print(f"Olá, {user}!")
print("Programa encerrado.")