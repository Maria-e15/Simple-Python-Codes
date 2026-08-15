import getpass as gp
login="12344455512"
senha="@A123456" 

l=input("Digite o login(cpf): ")
s=gp.getpass("Digite sua senha: ")

if login==l and senha==s:
    print(f'Bem vindo {login}')

else:
    print(f'Login ou senha incorretos!')