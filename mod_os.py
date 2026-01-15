import os

os.mkdir("C:\\Users\\kauan\\Desktop\\Teste")

print(os.getcwd())
print(os.listdir())
print(os.path.exists('arquivo.txt')) #Verifica se o arquivo existe
print(os.path.isfile('arquivo.txt'))#Verifica se o arquivo é um arquivo print(os.path.isdir('arquivo.txt'))
print(os.path.getsize('arquivo.txt'))#Verifica o tamanho do arquivo
os.remove('arquivo.txt')#Remove o arquivo
#Criar um arquivo
with open('arquivo.txt', 'w') as f: #'w' para escrever
    f.write('Ola mundo')
#Criar um diretorio
os.mkdir('diretorio')
#Remover um diretorio
# os.rmdir('diretorio')
# Acessar um diretorio
os.chdir('diretorio')
#Listar arquivos e diretorios
print(os.listdir())
#Criar uma pasta
os.makedirs('pasta/nova_pasta')
#Remover uma pasta
# os.removedirs('pasta/nova_pasta')
# Acessar uma pasta
os.chdir('pasta/nova_pasta')
#Criar um arquivo

#Teste

PastaFilho = 'Teste2'
PastaPiai = 'C:\\'
PastaCompleta = os.path.join(PastaPiai, PastaFilho)
print(PastaCompleta)
os.rename(PastaCompleta, 'Teste3')
os.rmdir('Teste3')
os.path.basename('C:\\Users\\kauan\\Desktop\\Teste')
os.path.dirname('C:\\Users\\kauan\\Desktop\\Teste') #ou os.cwd()


#Criar diretorio de forma Recursiva

PastaPai = os.cwd()
NovasPastas = 'America\\Brazil\\Sao_Paulo'
CaminhoCompleto = os.path.join(PastaPai, NovasPastas)
os.makedirs(CaminhoCompleto) #Cria as pastas de forma recursiva


#Criar um arquivo
os.cwd()
Manipulador = open('arquivo.txt', 'w') #'w' para escrever
Manipulador.write('Ola mundo')
Manipulador.close()
os.path.splitext('arquivo.txt')
os.remove('arquivo.txt')
