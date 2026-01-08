#Tratamento de erros usando Try, Except, Finally
def DividirNumeros(a, b):
    try:
        Resultado = a / b
    except ZeroDivisionError:
        return "Erro: Divisão por zero não é permitida."
    except TypeError:
        return "Erro: Tipos inválidos fornecidos. Por favor, insira números."
    else:
        return Resultado
    finally:
        print("Execução da função DividirNumeros concluída.")

 #Try e onde eu vou colocar o codigo que pode gerar um erro


def AcessarElementoLista(Lista, Indice):
    try:
        return Lista[Indice]
    except IndexError:
        return "Erro: Índice fora do intervalo da lista."
    else:
        return Lista[Indice]
    finally:
        print("Tentativa de acesso ao elemento da lista concluída.")    

#Exemplo de uso das funcoes de tratamento de erros
print(DividirNumeros(10, 2))  # Saída: 5.0
print(DividirNumeros(10, 0))  # Saída: Erro: Divisão por zero não é permitida.
print(DividirNumeros(10, 'a'))  # Saída: Erro: Tipos inválidos fornecidos. Por favor, insira números.
MinhaLista = [1, 2, 3, 4, 5]    
print(AcessarElementoLista(MinhaLista, 2))  # Saída: 3
print(AcessarElementoLista(MinhaLista, 10))  # Saída: Erro: Índice fora do intervalo da lista.
#Exemplo de uso do Finally
print(DividirNumeros(15, 3))  # Saída: 5
print(AcessarElementoLista(MinhaLista, 1))  # Saída: 2


#Tipos de erros para usar o except
#ZeroDivisionError - erro de divisao por zero
#IndexError - erro de indice fora do intervalo  
#TypeError - erro de tipo invalido
#ValueError - erro de valor invalido
#KeyError - erro de chave inexistente em dicionarios
#AttributeError - erro de atributo inexistente em objetos
#Importancia do tratamento de erros
#Permite que o programa continue executando mesmo quando ocorre um erro
#Melhora a experiencia do usuario, fornecendo mensagens de erro claras

try:
    n1 = int(input("Digite um numero: "))
    n2 = int(input("Digite um numero: "))

    if n2 < n1:
        print(n1 / n2)
    else:
        print("O segundo numero deve ser menor que o primeiro.")

except ValueError:
    print("Erro: Digite apenas números inteiros.")

except ZeroDivisionError:
    print("Erro: Não é possível dividir por zero.")


    
#excecoes raise

import math

def calcular_raiz_quadrada(numero):
    try:
        if numero < 0:
            raise ValueError("Número negativo não possui raiz quadrada real.")
        
    except ValueError as e:
        print(f"Erro: {e}")

    else:
        # só executa se NÃO houve erro
        return math.sqrt(numero)


########ex#####


try:
    n1 = int(input("Digite um número: "))
    n2 = int(input("Digite outro número: "))

    if n2 > n1:
        print("O segundo número deve ser menor que o primeiro.")

except ValueError:
    print("Erro: Digite apenas números inteiros.")

except ZeroDivisionError:
    print("Erro: Não é possível dividir por zero.")

else:
    print("Nenhum erro ocorreu. Execução finalizada com sucesso.")
