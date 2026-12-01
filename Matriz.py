matriz = [[10, 20, 30], [40, 50, 60]]
print("tamanho da linha: ",len(matriz))
for linha in range(len(matriz)):
    print(f"tamanho da coluna[{linha}]: ",len(matriz[linha]))
    for coluna in range(len(matriz[linha])):
        print(f"[{linha}] [{coluna}]:",matriz[linha][coluna])
                   

