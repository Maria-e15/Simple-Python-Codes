v1 = float(input("Digite a primeira nota: "))
v2 = float(input("Digite a segunda nota: "))

media = (v1+v2)/2

if media>7:
    print(f'Aprovado! Média: " {round(media,2)}')

elif media >= 5:
    print(f'Recuperação! Média: {round(media,2)}')

elif media >= 3:
    print(f'Pendurado! Média: {round(media,2)}')

else:
    print(f'Reprovado! Média:  {round(media,2)}')

#print(f'A média entre as duas notas é: {round(media,2)}')
# o round arredonda casa decimais