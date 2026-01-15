#Orientacao a Objs
#Classes e Objetos
#Objetos sao instancias de classes
class Veiculo:
    def __init__(self, Marca, Modelo):
        self.__Marca = Marca
        self.__Modelo = Modelo
        self.__num_Reg = None

    def Movimentar(self):
        print("O veículo se move")

    #Getters e Setters
    #get serve para pegar o valor da variavel privada
    #set serve para alterar o valor da variavel privada
    def getFabricanteModelo(self):
        return self.__Marca + " " + self.__Modelo   
    def setNumReg(self, num):
        self.__num_Reg = num
    def getReg(self):
        return self.__num_Reg     

MeuVeiculo = Veiculo("Fiat", "Palio")

print(MeuVeiculo.Marca)
print(MeuVeiculo.Modelo)
MeuVeiculo.Movimentar()
print(MeuVeiculo.getFabricanteModelo())
print(MeuVeiculo.setNumReg(1234))

#APRENDENDO HERANCA

class Moto(Veiculo):
    #O init nao precisa ser chamado
    def Movimentar(self):
        print("A moto se move")

MinhaMoto = Moto("Honda", "CG")
MinhaMoto.Movimentar()        


class Aviao(Veiculo):
    def __init__(self, Marca, Modelo,categoria):
        self.__categoria = categoria
        super().__init__(Marca, Modelo)

    def Movimentar(self):
        print("O avião se move")

    def getCapituraCategoria(self):
        return self.__categoria
meuAviao = Aviao("Boeing", "737", "Passageiro")
print(meuAviao.categoria)
meuAviao.Movimentar()
print(meuAviao.getCapituraCategoria())
