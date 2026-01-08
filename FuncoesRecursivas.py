#Funcoes Recursivas sao funcoes que se chamam a si mesmas
def Fatorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * Fatorial(n - 1)

def Fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    else:
        return Fibonacci(n - 1) + Fibonacci(n - 2)


if __name__ == "__main__":
    try:
        num = int(input("Digite um número inteiro: "))
        resp = Fibonacci(num)

    except ValueError as e:
        print(f"Erro: {e}")

    except TypeError:
        print("Erro: o valor informado não é um inteiro.")

    except OverflowError:
        print("Erro: número muito grande para calcular.")

    else:
        print(f"Fibonacci {resp}")

    finally:
        print("Processamento finalizado.")
