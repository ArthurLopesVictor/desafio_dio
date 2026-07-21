nome = input("Qual o nome do heroi?: ")
qnt_xp = int(input("Qual a quantia de XP que seu heroi tem ?: "))
rank = []

if qnt_xp < 1000:
    rank.append("Ferro")
elif qnt_xp > 1001 and qnt_xp <= 2000:
    rank.append("Prata")
elif qnt_xp > 2001 and qnt_xp <= 5000:
    rank.append("Bronze")
elif qnt_xp > 5001 and qnt_xp <= 7000:
    rank.append("Ouro")
elif qnt_xp > 7001 and qnt_xp <= 8000:
    rank.append("Platina")
elif qnt_xp > 8001 and qnt_xp <= 9000:
    rank.append("Ascendente")
elif qnt_xp > 9001 and qnt_xp <= 10000:
    rank.append("Imortal")
else:
    rank.append("Radiante")

print(f"O heroi de nome {nome} está no nivel {rank[0]}")