
# ============================================================
# 1. IMPORTAÇÃO DAS BIBLIOTECAS
# ============================================================

# OpenCV: biblioteca utilizada para leitura, processamento
# e recorte das imagens do eletrocardiograma.
import cv2

# OS: biblioteca utilizada para criar diretórios
# e manipular caminhos de arquivos.
import os


# ============================================================
# 2. DEFINIÇÃO DOS ARQUIVOS E DIRETÓRIOS
# ============================================================

# Caminho da imagem de referência que contém as 12 derivações
# organizadas em uma grade de 3 linhas por 4 colunas.
IMG = "padrao_12derivacoes.jpg"

# Diretório onde serão armazenadas as imagens individuais
# de cada derivação após o recorte.
OUT = "templates"

# Cria o diretório de saída caso ele ainda não exista.
# exist_ok=True evita erro caso a pasta já esteja criada.
os.makedirs(OUT, exist_ok=True)


# ============================================================
# 3. IDENTIFICAÇÃO DAS DERIVAÇÕES
# ============================================================

# Lista com os nomes das 12 derivações do ECG.
#
# A ordem dos rótulos corresponde à ordem de leitura da imagem:
# da esquerda para a direita e de cima para baixo.
#
# Essa sequência é utilizada para nomear cada imagem recortada.

ROTULOS = [
    "I", "aVR", "V1", "V4",
    "II", "aVL", "V2", "V5",
    "III", "aVF", "V3", "V6"
]


# ============================================================
# 4. LEITURA DA IMAGEM DE REFERÊNCIA
# ============================================================

# Carrega a imagem original utilizando o OpenCV.
img = cv2.imread(IMG)

# Verifica se a imagem foi encontrada e carregada corretamente.
# Caso contrário, interrompe a execução e apresenta uma mensagem
# informando que não foi possível abrir o arquivo.
if img is None:
    raise RuntimeError("❌ Não consegui abrir padrao_12derivacoes.jpg")


# ============================================================
# 5. IDENTIFICAÇÃO DAS DIMENSÕES DA IMAGEM
# ============================================================

# Obtém a altura (H) e a largura (W) da imagem.
# img.shape retorna as dimensões no formato:
# (altura, largura, canais de cor).
H, W = img.shape[:2]

# Divide a largura total da imagem em quatro partes iguais,
# correspondentes às quatro colunas da grade.
cell_w = W // 4

# Divide a altura total da imagem em três partes iguais,
# correspondentes às três linhas da grade.
cell_h = H // 3


# ============================================================
# 6. RECORTE INDIVIDUAL DAS 12 DERIVAÇÕES
# ============================================================

# Índice utilizado para percorrer a lista de rótulos
# e associar cada recorte à sua respectiva derivação.
i = 0

# Percorre as três linhas da imagem.
for linha in range(3):

    # Percorre as quatro colunas de cada linha.
    for col in range(4):

        # Calcula a coordenada horizontal inicial do recorte.
        x1 = col * cell_w

        # Calcula a coordenada vertical inicial do recorte.
        y1 = linha * cell_h

        # Calcula a coordenada horizontal final do recorte.
        x2 = (col + 1) * cell_w

        # Calcula a coordenada vertical final do recorte.
        y2 = (linha + 1) * cell_h

        # Recorta a região correspondente à posição atual
        # utilizando as coordenadas calculadas.
        crop = img[y1:y2, x1:x2]

        # Define o nome do arquivo utilizando a sigla
        # correspondente à derivação atual.
        # Exemplo: I.png, aVR.png, V1.png.
        nome = ROTULOS[i] + ".png"

        # Salva a imagem recortada no diretório de saída.
        cv2.imwrite(os.path.join(OUT, nome), crop)

        # Exibe no terminal uma mensagem indicando
        # que a imagem da derivação foi gerada.
        print("✔ Gerado:", nome)

        # Avança para o próximo rótulo da lista,
        # garantindo que cada recorte receba o nome correto.
        i += 1
