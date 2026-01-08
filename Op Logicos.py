#Os principaus operadores lógicos em Python são:
# and (E)
# or (OU)
# not (NÃO)
a = True
b = False
print(a and b)  # Saída: False, pois ambos precisam ser True para resultar em True
print(a or b)   # Saída: True, pois pelo menos um dos valores é
print(not a)    # Saída: False, pois inverte o valor de 'a' True
#Exemplos de Uso dos Operadores Lógicos'
if a and b:
    print("Ambos são verdadeiros")
else:
    print("Pelo menos um é falso")
if a or b:
    print("Pelo menos um é verdadeiro")
else:
    print("Ambos são falsos")
if not b:
    print("b é falso")
else:
    print("b é verdadeiro") 
#Combinação de Operadores Lógicos
x = 10
y = 20
if (x < y) and (y > 15):
    print("x é menor que y e y é maior que 15") 
else:
    print("Uma das condições não é verdadeira")
if (x > y) or (y > 15):
    print("Pelo menos uma das condições é verdadeira")
else:
    print("Nenhuma das condições é verdadeira")
if not (x > y):
    print("x não é maior que y")
else:
    print("x é maior que y")
#Tabela Verdade dos Operadores Lógicos
# a     b     a and b   a or b   not a
# True  True   True     True    False
# True  False  False    True    False
# False True   False    True    True
# False False  False    False   True
#Uso de Parênteses para Prioridade
x = 5
y = 10
z = 15
a = (x < y) and (y > z)
b = (x < y) or (y > z)
c = not (x < y)
print(a)  # Saída: False, pois x é menor que y e y é maior que z
print(b)  # Saída: True, pois x é menor que y ou y é maior que z
print(c)  # Saída: False, pois x é menor que 
#Ex Teste

altura = 1.75  # em metros
peso = 70      # em kg

imc = peso / (altura ** 2)

print(f"IMC = {imc:.2f}")
if imc < 18.5:
    print("Abaixo do peso")
else: 
    if imc < 24.9:
        print("Peso normal")
    else:
        if imc < 29.9:
            print("Sobrepeso")
        else:
            print("Obesidade")


#Ex Teste 2
idade = 20
altura = 1.80
msg = 'pode participar' if idade >= 18 and altura >= 1.60 else 'não pode participar'
print(msg)

#Ex Teste 3

janela = 'aberta'
porta = 'aberta'
alarma =  'desativada' if janela == 'fechada' and porta == 'fechada' else 'ativada'
print(f'A alarme está {alarma}')