def main():
    numeros = []
    soma = 0
    multiplicacao = 1
    
    #Entrada de dados e Processamento.
    #Solicita que o usuário digite 10(dez) números inteiros.
    #Realiza o cálculo da soma e da multiplicação dos números lidos.
    for i in range(10):
        n = int(input(f"Digite o {i+1}º número inteiro: "))
        numeros.append(n)
        soma += n
        multiplicacao *= n
        
    #Saida de dados.
    #Mostra ao usuário uma lista com os números digitados e o resultado do cálculo realizado, a soma e a multiplicação dos números. 
    print(f"Números digitados: {numeros}")
    print(f"A soma dos números: {soma}")
    print(f"Multiplicação dos números: {multiplicacao}")

if __name__ == '__main__':
    main()
    
