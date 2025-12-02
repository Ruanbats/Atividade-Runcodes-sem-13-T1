def main():
    numeros = []
    par = []
    impar = []
    
    #Entrada de dados e processamento.
    #Solicita que o usuário digite 20 números inteiros.
    #Realiza os processos lógicos, para criar três listas diferentes: uma lista com todos os números; uma lista com os números pares; e uma lista com os números ímpares.
    print("Digite 20 números inteiros para obter: Uma lista com estes números; Uma lista com os números pares; E uma lista com os números ímpares.")
    for i in range(20):
        n = int(input(f"Digite o {i+1}º número: "))
        numeros.append(n)

        if n % 2 == 0:
            par.append(n)
        else:
            impar.append(n)
            
    #Saida de dados.
    #Mostra ao usuário o resultado das operações lógicas, as listas que foram criadas.
    print(f"Lista completa: {numeros}")
    print(f"Lista de números pares: {par}")
    print(f"Lista de números ímpares: {impar}")


if __name__ == '__main__':
    main()
    
