# for mensagem in range(1,11):
#     print(f"Contagem: {mensagem}")

# numero = 1
# wile numero <=10:
# print(f"numero: {numero}")
#  numero+=1

# texto = "python eh 10"
# for letra in texto:
#   print(f"A letra é: {letra}")

# senha = ""
# while senha  != 'python':
#     senha = input("Digite a sua senha:")
#     if senha == 'python':
#         break
#     print("Senha errada. Coloque a senha correta.")

# print("Acesso permitido")

usuario_correto = "victor"
senha_correta = "debian1234"

while True:
    usuario = input("Digite seu usuário: ")
    senha = input("Digite a sua senha:")

    if usuario.lower() == usuario_correto and senha == senha_correta:
        print("Loguin realizado com sucesso")
        break
    else:
        print("Usuário e senha incoretos ! Tente novamente")
