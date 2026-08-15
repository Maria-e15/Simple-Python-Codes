curso = input("Digite o seu curso:\ni - IA\np - Python\nm - Mecânica\nop:")

if curso.lower() =="i":
    print("Sala C10")

elif curso.lower() =="p":
    print("sala D21")

elif curso.lower() =="m":
    print("Oficina")

else:
    print("Opção Inválida")