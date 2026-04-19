def calcular_media(n1, n2, n3):
    return (n1 + n2 + n3) / 3

def verificar_situacao(media):
    if media >= 7:
        return "Aprovado!"
    elif 5 <= media < 7:
        return "Recuperação!"
    else:
        return "Reprovado!"

# Entrada de dados
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Processamento
media = calcular_media(nota1, nota2, nota3)
situacao = verificar_situacao(media)

# Saída
print(f"Média: {media:.2f}")
print(f"Situação: {situacao}")