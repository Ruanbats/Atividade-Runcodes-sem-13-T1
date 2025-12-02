def lists(n):
    lista_a = [0] * n
    print(f"Lista preenchida com zeros: {lista_a}")

    lista_b = [i+1 for i in range(n)]
    print(f"Lista com números de 1 a {n}: {lista_b}")

    lista_c = []
    print(f"Digite {n} valores inteiros:")
    for i in range(n):
        valor = int(input(f"Valor {i + 1}: "))
        lista_c.append(valor)
    print(f"Lista com valores lidos: {lista_c}")

    lista_d = []
    print(f"Digite {n} valores inteiros para lista inversa:")
    for i in range(n):
        valor = int(input(f"Valor {i + 1}: "))
        lista_d.insert(0, valor)
    print(f"Lista preenchida na ordem inversa: {lista_d}")

def main():
    #Entrada de dados
    #Solicita que o usuário insira um valor inteiro para a variável número n(n).
    n = int(input("Digite um número: "))

    #Processamento e saida de dados.
    #Realiza os processos lógicos, para a criar as listas solicitadas.
    #Mostra ao usuário as listas a, b, c, d.
    l = lists(n)

if __name__ == '__main__':
    main()
    
