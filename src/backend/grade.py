
# ============================================================
# 1. IMPORTAÇÃO DAS BIBLIOTECAS
# ============================================================

# OpenCV: biblioteca utilizada para processamento e análise de imagens.
import cv2

# NumPy: permite converter e manipular imagens como matrizes.
import numpy as np

# Pillow: utilizada para abrir, manipular e recortar imagens.
from PIL import Image


# ============================================================
# 2. MAPEAMENTO DAS 12 DERIVAÇÕES DO ELETROCARDIOGRAMA
# ============================================================

# Define a posição de cada derivação dentro de uma grade de
# 3 linhas por 4 colunas.
#
# Cada tupla representa:
# (índice da linha, índice da coluna).
#
# A organização segue a disposição convencional das 12 derivações
# utilizada neste projeto.

GRID = {
    "I":   (0,0), "aVR": (0,1), "V1": (0,2), "V4": (0,3),
    "II":  (1,0), "aVL": (1,1), "V2": (1,2), "V5": (1,3),
    "III": (2,0), "aVF": (2,1), "V3": (2,2), "V6": (2,3)
}


# ============================================================
# 3. CONVERSÃO ENTRE FORMATOS DE IMAGEM
# ============================================================

def pil_to_cv(img):

    # Converte uma imagem do formato PIL para o formato OpenCV.
    # O OpenCV utiliza a ordem de canais BGR, enquanto o PIL utiliza RGB.
    return cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)


def cv_to_pil(img):

    # Converte uma imagem do formato OpenCV (BGR) para PIL (RGB).
    # Essa conversão permite continuar utilizando os recursos
    # de manipulação de imagens da biblioteca Pillow.
    return Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))


# ============================================================
# 4. DETECÇÃO AUTOMÁTICA DA FOLHA DO ECG
# ============================================================

def detectar_folha(img):

    # Converte a imagem original para escala de cinza,
    # facilitando as operações de processamento e segmentação.
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Aplica um desfoque Gaussiano para reduzir ruídos
    # e pequenas variações na imagem.
    blur = cv2.GaussianBlur(gray, (21,21), 0)

    # Aplica o método de limiarização de Otsu para separar
    # regiões claras e escuras automaticamente.
    _, th = cv2.threshold(
        blur,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    # Inverte as cores da imagem binarizada.
    th = 255 - th

    # Cria um elemento estruturante retangular de 35x35 pixels,
    # utilizado na operação morfológica seguinte.
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (35,35))

    # Aplica o fechamento morfológico para unir regiões próximas
    # e reduzir pequenas interrupções nas áreas identificadas.
    th = cv2.morphologyEx(th, cv2.MORPH_CLOSE, kernel)

    # Identifica os contornos externos presentes na imagem.
    cnts, _ = cv2.findContours(
        th,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # Caso nenhum contorno seja encontrado, retorna None,
    # indicando que não foi possível identificar a folha.
    if not cnts:
        return None

    # Seleciona o maior contorno encontrado,
    # considerado a região candidata à folha do ECG.
    c = max(cnts, key=cv2.contourArea)

    # Calcula o retângulo delimitador do contorno selecionado.
    x,y,w,h = cv2.boundingRect(c)

    # Retorna as coordenadas dos limites da região:
    # (x inicial, y inicial, x final, y final).
    return x,y,x+w,y+h


# ============================================================
# 5. PRÉ-PROCESSAMENTO DA IMAGEM
# ============================================================

def preprocess(img_pil):

    # Verifica se a imagem está na orientação vertical.
    # Caso esteja, realiza uma rotação de 90 graus para
    # posicioná-la horizontalmente.
    if img_pil.height > img_pil.width:
        img_pil = img_pil.rotate(90, expand=True)

    # Converte a imagem PIL para o formato utilizado pelo OpenCV.
    cv = pil_to_cv(img_pil)

    # Executa a detecção automática da região da folha.
    box = detectar_folha(cv)

    # Se nenhum contorno for identificado, retorna a imagem original
    # já com a orientação ajustada, sem realizar o recorte.
    if box is None:
        return img_pil

    # Recupera as coordenadas da região identificada.
    x1,y1,x2,y2 = box

    # Recorta a imagem utilizando os limites encontrados.
    corte = cv[y1:y2, x1:x2]

    # Converte novamente o resultado para o formato PIL.
    return cv_to_pil(corte)


# ============================================================
# 6. EXTRAÇÃO AUTOMÁTICA DAS 12 DERIVAÇÕES
# ============================================================

def cortar_derivacoes_automatico(img):

    # Realiza o pré-processamento da imagem:
    # ajuste de orientação e tentativa de detecção da folha.
    base = preprocess(img)

    # Obtém as dimensões da imagem após o pré-processamento.
    w, h = base.size

    # Divide a largura em quatro partes iguais,
    # correspondentes às quatro colunas da grade.
    cell_w = w // 4

    # Divide a altura em três partes iguais,
    # correspondentes às três linhas da grade.
    cell_h = h // 3

    # Dicionário que armazenará as imagens recortadas,
    # identificadas pelas siglas das derivações.
    cortes = {}

    # Percorre o mapeamento das derivações e suas posições na grade.
    for deriv, (linha, col) in GRID.items():

        # Calcula a coordenada horizontal inicial do recorte.
        x0 = col * cell_w

        # Calcula a coordenada vertical inicial do recorte.
        y0 = linha * cell_h

        # Calcula a coordenada horizontal final do recorte.
        x1 = (col + 1) * cell_w

        # Calcula a coordenada vertical final do recorte.
        y1 = (linha + 1) * cell_h

        # Recorta a região correspondente à derivação atual
        # e armazena a imagem no dicionário utilizando sua sigla.
        cortes[deriv] = base.crop((x0, y0, x1, y1))

    # Retorna todas as 12 derivações extraídas individualmente.
    return cortes
