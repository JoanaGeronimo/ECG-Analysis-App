
# ============================================================
# 1. IMPORTAÇÃO DAS BIBLIOTECAS
# ============================================================

# OS: utilizado para criar diretórios e manipular caminhos de arquivos.
import os

# NumPy: biblioteca para manipulação de matrizes e dados numéricos.
import numpy as np

# Pillow: biblioteca utilizada para leitura, manipulação e recorte de imagens.
from PIL import Image


# ============================================================
# 2. IDENTIFICAÇÃO DAS 12 DERIVAÇÕES DO ECG
# ============================================================

# Lista com as siglas das 12 derivações do eletrocardiograma.
#
# A ordem corresponde à disposição das derivações na imagem,
# considerando uma grade de 3 linhas por 4 colunas.
#
# A sequência é utilizada para identificar e nomear cada recorte.

DERIVACOES = [
    "I", "aVR", "V1", "V4",
    "II", "aVL", "V2", "V5",
    "III", "aVF", "V3", "V6"
]


# ============================================================
# 3. FUNÇÃO DE EXTRAÇÃO DAS DERIVAÇÕES
# ============================================================

def extrair_derivacoes_por_template(img_pil, salvar_debug=True):

    # Verifica a orientação da imagem recebida.
    # Caso a altura seja maior que a largura, realiza uma rotação
    # de 90 graus para posicionar o ECG horizontalmente.
    if img_pil.height > img_pil.width:
        img_pil = img_pil.rotate(90, expand=True)

    # Obtém a largura (w) e a altura (h) da imagem.
    w, h = img_pil.size

    # Divide a largura total da imagem em quatro partes iguais,
    # correspondentes às quatro colunas da grade.
    cell_w = w // 4

    # Divide a altura total da imagem em três partes iguais,
    # correspondentes às três linhas da grade.
    cell_h = h // 3

    # Dicionário que armazenará as imagens recortadas,
    # associando cada imagem à sua respectiva derivação.
    cortes = {}

    # Índice utilizado para percorrer a lista DERIVACOES
    # e identificar cada recorte na sequência correta.
    idx = 0

    # Verifica se o salvamento dos arquivos de depuração está ativado.
    if salvar_debug:

        # Cria o diretório de debug caso ele ainda não exista.
        # exist_ok=True evita erros caso a pasta já esteja criada.
        os.makedirs("debug_cortes", exist_ok=True)

    # ========================================================
    # 4. PERCORRER A GRADE E RECORTAR AS DERIVAÇÕES
    # ========================================================

    # Percorre as três linhas da imagem.
    for linha in range(3):

        # Percorre as quatro colunas de cada linha.
        for col in range(4):

            # Recupera o nome da derivação correspondente
            # à posição atual na grade.
            nome = DERIVACOES[idx]

            # Calcula a coordenada horizontal inicial do recorte.
            x0 = col * cell_w

            # Calcula a coordenada vertical inicial do recorte.
            y0 = linha * cell_h

            # Calcula a coordenada horizontal final do recorte.
            x1 = (col + 1) * cell_w

            # Calcula a coordenada vertical final do recorte.
            y1 = (linha + 1) * cell_h

            # Recorta a região da imagem correspondente
            # à derivação atual, utilizando as coordenadas calculadas.
            crop = img_pil.crop((x0, y0, x1, y1))

            # Armazena a imagem recortada no dicionário,
            # utilizando a sigla da derivação como identificador.
            cortes[nome] = crop

            # Caso a depuração esteja ativada, salva uma cópia
            # do recorte individual para inspeção visual.
            if salvar_debug:

                # O nome do arquivo contém o índice e a sigla
                # da derivação para facilitar sua identificação.
                # Exemplo: 00_I.png, 01_aVR.png, 02_V1.png.
                crop.save(f"debug_cortes/{idx:02d}_{nome}.png")

            # Avança para a próxima derivação da lista.
            idx += 1

    # ========================================================
    # 5. RETORNO DOS RESULTADOS
    # ========================================================

    # Retorna um dicionário contendo as 12 imagens recortadas,
    # identificadas pelas respectivas siglas das derivações.
    return cortes
