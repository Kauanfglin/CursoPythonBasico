#EX DE BINARIO

num = int(input())
binario = []
i = 0
while num > 0:
     binario.append(num % 2)
     num = num // 2
     i+=1

for index in range(i - 1, -1, -1):
   print(binario[index], end='')


#segundo jeito 
num = int(input())
binario = []

while num > 0:
    binario.append(num % 2)
    num //= 2

for bit in reversed(binario):
    print(bit, end='')



#para copiar uma lista
aux = binario[:]
aux.reversed()