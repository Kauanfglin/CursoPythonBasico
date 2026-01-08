#Aprendendo os Operadores Aritméticos em Python

a = 20
b = 20
soma = a + b
subtracao = a - b
multiplicacao = a * b
divisao = a / b
divisao_inteira = a // b
exponenciacao = a ** b
modulo = a % b
print(soma, subtracao, multiplicacao, divisao, divisao_inteira, exponenciacao, modulo)
#Operadores Aritméticos
# + Adição
# - Subtração
# * Multiplicação   
# / Divisão 
# // Divisão Inteira
# ** Exponenciação
# % Módulo (Resto da Divisão)
#Ordem de Precedência dos Operadores Aritméticos
#1º Parênteses ()
#2º Exponenciação **
#3º Multiplicação, Divisão, Divisão Inteira e Módulo
#4º Adição e Subtração
#Obs: Operadores com a mesma precedência são avaliados da esquerda para a direita.
#Exemplos de Operações com Diferentes Precedências
resultado1 = 10 + 3 * 5  # Multiplicação antes da Adição
resultado2 = (10 + 3) * 5  # Parênteses alteram a ordem
print(resultado1)  # Saída: 25
print(resultado2)  # Saída: 55
a = 50
a += 10  # Equivalente a a = a + 10
print(a)  # Saída: 60
b = 30
b -= 5  # Equivalente a b = b - 5
print(b)  # Saída: 25
c = 4
c *= 3  # Equivalente a c = c * 3
print(c)  # Saída: 12
d = 10
d /= 2  # Equivalente a d = d / 2
print(d)  # Saída: 5.0
#.....
#Para pedir que o usuário insira valores, usamos a função input()
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
soma  = num1 + num2
print("A soma dos números é:", soma)