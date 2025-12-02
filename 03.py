def lists(n):
    print("Preencha a lista com valores reais:")
    l_reais = [float(input(f"Valor {_+1}: ")) for _ in range(n)]
    print(f"Valores na ordem inversa: {l_reais[::-1]}")

    print("Digite as notas:")
    l_notas = [float(input(f"Nota {_+1}: ")) for _ in range(n)]
    print(f"Notas digitadas: {l_notas}")
    if n == 0:
        print("SEM NOTAS")
    else:
        media = sum(l_notas) / n
        print(f"Média: {media:.1f}")

    print("Digite as letras:")
    l_letras = [input(f"Letra {_+1}: ")[0] for _ in range(n)]
    vogais = sum(1 for letra in l_letras if letra.lower() in 'aeiou')
    print(f"Quantidade de vogais: {vogais}")

    consoantes = [letra for letra in l_letras if letra.lower() not in 'aeiou']
    print(f"Consoantes: {consoantes}")

def main():
    #Entrada de dados.
    #Solicita que o usuário digite um valor para a variável número n(n).
    n = int(input("Digite o número de elementos: "))

    #Processamento e saida de dados.
    #Chama a função, que raeliza os processos lógicos e cálculos, para criar as listas solicitadas.
    #Mostra ao usuário o resultado dos processos lógicos, as listas a, b, c.
    l = lists(n)


if __name__ == '__main__':
    main()
