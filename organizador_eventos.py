# Dicionário para agrupar participantes por tema
eventos = {}

# Entrada do número de participantes
n = int(input().strip())

# TODO: Crie um loop para armazenar participantes e seus temas:
for _ in range(n):
    linha = input().strip()

    # Encontra a última ocorrência de espaço para separar nome e preço
    posicao_espaco = linha.rfind(",")

    # Separa o nome do produto e o preço
    nome = linha[:posicao_espaco]
    tema = (linha[posicao_espaco + 1:])

    # Adiciona ao dicionário
    if tema not in eventos:
        eventos[tema] = []
    eventos[tema].append(nome)
print(eventos)

# Exibe os grupos organizados
for tema, participantes in eventos.items():
    print(f"{tema}: {', '.join(participantes)}")