usuarios = {
    "admin" : "1234",
    "jose" : "abcd",
    "roberto" : "senha"
}
tentativas = 0

while tentativas < 3:

 usuario = input("Usuário: ")
 senha = input("Senha: ")

if usuario in usuarios and usuarios[usuario] == senha:
    print ("Bem-Vindo, Login realizado com sucesso")
    
else:
    
    print("Senha ou Usuário Incorretos, tente novamente")

tentativas += 1

if tentativas == 3:
   ("Número de Tentativas Atingido")
else:
   print("")
