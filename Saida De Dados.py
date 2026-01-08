#Sintaxe
#print(Objetos,argumentos)
msg = 'Olá, Mundoooo!'
print(msg)  # Imprime uma mensagem simples
print ("A soma de 2 + 2 é:", 2 + 2)  # Imprime uma mensagem com o resultado de uma operação
#Parâmetros Comuns da Função print()
#sep: Define o separador entre múltiplos objetos
print("Python", "é", "legal", sep="-")  # Saída: Python-é-legal
#end: Define o que é impresso no final (padrão é uma nova linha)
print("Primeira linha", end=" | ")  # Saída: Primeira linha |
print("Segunda linha")  # Saída: Primeira linha | Segunda linha         
#file: Define o objeto de saída (padrão é sys.stdout)
import sys
print("Mensagem", file=sys.stderr)  # Imprime na saída de erro
#flush: Força a limpeza do buffer de saída
print("Mensagem com flush", flush=True)  # Imprime imediatamente
#Formatando a Saída com f-strings
nome = "Alice"
idade = 30
print(f"Nome: {nome}, Idade: {idade}")  # Saída: Nome: Alice, Idade: 30
#Formatando Números
print(f"O valor de pi é: {3.14159:.2f}")  # Saída: O valor de pi é: 3.14
#Formatando Strings
texto = "Python"
print(f"{texto:^20}")  # Centraliza o texto em um campo de 20 caracteres
#Usando Múltiplas Linhas com print()
print("""Linha 1
Linha 2 
Linha 3""")  # Imprime múltiplas linhas
#Exemplo Completo
nome = "Bob"
idade = 25
altura = 1.75
print(f"Nome: {nome}\nIdade: {idade} anos\nAltura: {altura:.2f} m")  # Imprime informações formatadas
#Saída:
#Nome: Bob
#Idade: 25 anos
#Altura: 1.75 m 
#Conclusão
#A função print() é uma ferramenta poderosa para exibir informações em Python. Compreender seus parâmetros e técnicas de formatação permite criar saídas claras e organizadas.  Explore essas funcionalidades para melhorar a apresentação dos seus dados!


#Formatacao
nome = 'Kauan'
idade = 19
msgf = " Nome: {} Idade: {} ".format(nome, idade)
print(msgf)