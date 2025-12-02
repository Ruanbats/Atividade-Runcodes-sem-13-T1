def main():
    #Entrada de dados.
    #Solicita que o usuário digite 25 elementos para formar duas listas diferentes lista A(list_a) e lista B(list_b).
    list_a = []
    list_b = []
    print("Digite elementos para duas listas A e B contendo 25 elementos inteiros cada, para gerar uma lista C de 50 elementos, cujos elementos são intercalados dos elementos de A e B.")
    print("Digite os 25 elementos para lista A:")
    for i in range(25):
        l_a = int(input(f"Elemento {i+1}: "))
        list_a.append(l_a)
        
    print("Digite os 25 elementos para lista B:")   
    for i in range(25):
        l_b = int(input(f"Elemento {i+1}: "))
        list_b.append(l_b)

    #Processamento.
    #Realiza a intercalação dos elementos nas listas A e B, para criar uma terceira lista.
    list_c = []
    for i in range(25):
        list_c.append(list_a[i])
        list_c.append(list_b[i])
        
    #Saida de dados.
    #Mostra ao usuário a lista A, lista B e lista C.
    print(f"Lista A: {list_a}")
    print(f"Lista B: {list_b}")
    print(f"Lista C(intercalada): {list_c}")
if __name__ == '__main__':
    main()
    
