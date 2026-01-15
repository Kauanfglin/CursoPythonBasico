import os
os.chdir("C:\\Users\\PC\\Curso Python Basico\\TesteParaRenomear")
print(f"Diretorio atual: {os.getcwd()}")
padrao_nome = input("Digite o padrão de renomeação: ")
for contador,arv in enumerate(os.listdir()):# enumerate cria um contador e um iteravel que pode ser percorrido com o for
    if os.path.isfile(arv):
        NomeArq,ExtensaoArq = os.path.splitext(arv) 
        NomeArq = padrao_nome + ' '+ str(contador)
        NovoNomeArq = NomeArq + ExtensaoArq
        os.rename(arv,NovoNomeArq)