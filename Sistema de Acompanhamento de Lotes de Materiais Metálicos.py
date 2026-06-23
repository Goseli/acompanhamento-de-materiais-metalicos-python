############ ENTRADA ############
def cadastrar_lotes ():
  # Realiza o cadastro dos lotes e valida os índices de corrosão
  lotes= []
  quantidade_lotes = int(input("Digite a quantidade de lotes a serem registrados: ")) 

  for i in range(quantidade_lotes):
    codigo = input("Código do lote: ")
    metal = input("Nome do metal: ")
    corrosao = int(input("Índice de corrosão: ")) 

    while corrosao < 0 or corrosao > 10: #validação do valor inserido
      print("Valor inválido. Digite um valor entre 0 e 10.")
      corrosao = int(input("Índice de corrosão: "))

    lote = [codigo, metal, corrosao] 

    lotes.append(lote) 

  return lotes

############ PROCESSAMENTO ############

def calcular_media(lotes):
  # Calcula a média dos índices de corrosão cadastrados
  soma = 0 
  for lote in lotes:
    soma = soma + lote[2] 

  if len(lotes) > 0:
    return soma / len(lotes)

def calcular_maior(lotes):
  #Encontra o lote com maior índice de corrosão
  maior = lotes[0] #assumindo que maior é o primeiro
  for lote in lotes: 
    if lote[2] > maior[2]: 
      maior = lote
  return maior

def calcular_menor(lotes):
  # Encontra o lote com menor índice de corrosão
  menor = lotes[0] #assumindo que o menor é o primeiro
  for lote in lotes: 
    if lote[2] < menor[2]: 
      menor = lote
  return menor

def calcular_maiores(lotes, media):
  # Cria uma lista com os materiais acima da média de corrosão
  maiores_corrosoes = []
  for lote in lotes: 
    if lote[2] > media:
      maiores_corrosoes.append(lote)

  return maiores_corrosoes

def calcular_menores(lotes, media):
  # Cria uma lista com os materiais abaixo ou iguais a média de corrosão
  menores_corrosoes = []
  for lote in lotes: 
    if lote[2] <= media:
      menores_corrosoes.append(lote)

  return menores_corrosoes

############ SAÍDA ############
def mostrar_relatorio(lotes, media, maior, menor, maiores_corrosoes, menores_corrosoes):
  # Exibe o relatório final com os resultados da análise
  print("\n=== RELATÓRIO FINAL ===")

  for lote in lotes:
      print(f"{lote[0]} -> {lote[1]} | Corrosão: {lote[2]}")

  print(f"\nMédia dos índices de corrosão: {media}")

  print(f"\nMaterial de maior corrosão:")
  print(f"{maior[0]} -> {maior[1]} ({maior[2]})")

  print(f"\nMaterial de menor corrosão:")
  print(f"{menor[0]} -> {menor[1]} ({menor[2]})")

  print("\nMateriais de alta corrosão:")
  for lote in maiores_corrosoes:
      print(f"{lote[0]} -> {lote[1]} ({lote[2]})")

  print("\nMateriais de baixa corrosão:")
  for lote in menores_corrosoes:
      print(f"{lote[0]} -> {lote[1]} ({lote[2]})")

def main():
  # Coordena a execução do programa
  lotes = cadastrar_lotes()

  if len(lotes) == 0:
        print("Nenhum lote foi cadastrado.")
        return

  media = calcular_media(lotes)
  maior = calcular_maior(lotes)
  menor = calcular_menor(lotes)
  maiores_corrosoes = calcular_maiores(lotes, media)
  menores_corrosoes = calcular_menores(lotes, media)
  mostrar_relatorio(
        lotes,
        media,
        maior,
        menor,
        maiores_corrosoes,
        menores_corrosoes
    )
  

main()



