entrada = input("Digite um número")

try:
    numero = float(entrada)
    if 10 <= numero <= 20:
        print(f"O número {numero} está entre 10 e 20.")
    else:
        print (f"O número {numero} Não está entre 10 e 20")