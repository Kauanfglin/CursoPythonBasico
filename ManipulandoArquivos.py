try:
    Manipulador = open("Arquivo.txt", "r", encoding="utf-8")
    texto = input("Digite o texto que deseja adicionar ao arquivo: ")

    encontrado = False

    for linha in Manipulador:
        if texto in linha:
            print(f"O texto '{texto}' foi encontrado na linha: {linha}")
            encontrado = True
            break

    Manipulador.close()

    if encontrado:
        print("Nada foi adicionado.")
    else:
        Manipulador = open("Arquivo.txt", "a", encoding="utf-8")
        Manipulador.write(texto + "\n")
        Manipulador.close()
        print("Texto adicionado.")

except IOError:
    print("nao foi possivel abrir o arquivo")

finally:
    #Mostrar o conteudo do arquivo
    Manipulador = open("Arquivo.txt", "r", encoding="utf-8")
    print(Manipulador.read())
    Manipulador.close()



    #a = append adicionar ele substitui
    #r = read ler
    #w = write escrever

    Frutas = ['Morango\n', 'banana\n', 'Cereja\n']
    Manipulador = open("Arquivo.txt", "w", encoding="utf-8")
    Manipulador.writelines(Frutas)
    Manipulador.close()

    #Se eu tivesse as frutas num arquivo usaria Frutas.dat