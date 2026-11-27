
# ============================================================
# 1. IMPORTAÇÃO DAS BIBLIOTECAS
# ============================================================

# FastAPI: criação da API que recebe as imagens e disponibiliza
# os resultados da análise.
from fastapi import FastAPI, UploadFile, File

# Middleware responsável por permitir a comunicação entre
# o frontend e o backend através de requisições HTTP.
from fastapi.middleware.cors import CORSMiddleware

# Pillow: leitura, conversão e manipulação de imagens.
from PIL import Image

# io: permite trabalhar com imagens diretamente na memória.
# os: manipulação de diretórios e caminhos de arquivos.
# torch: biblioteca utilizada para execução dos modelos de IA.
import io, os, torch

# torchvision: transformações de imagens e arquitetura ResNet18.
from torchvision import transforms, models

# nn: componentes para construção e configuração das redes neurais.
import torch.nn as nn


# Importação dos nomes completos das anomalias cardíacas.
from nomes_completos import NOMES_COMPLETOS

# Importação do mapeamento entre anomalias e suas derivações necessárias.
from anomalias import ANOMALIAS_INFO

# Função responsável por extrair as 12 derivações do ECG.
from extrator import extrair_derivacoes_por_template


# ============================================================
# 2. CONFIGURAÇÃO DA API
# ============================================================

# Inicialização da aplicação FastAPI.
app = FastAPI()

# Configuração do CORS (Cross-Origin Resource Sharing).
# Permite que aplicações executadas em outras origens,
# como o frontend Ionic/Angular, realizem requisições à API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)


# ============================================================
# 3. CONFIGURAÇÃO DOS MODELOS DE INTELIGÊNCIA ARTIFICIAL
# ============================================================

# Diretório onde estão armazenados os pesos dos nove modelos treinados.
MODELO_DIR = "models"

# Verifica automaticamente se existe uma GPU NVIDIA disponível.
# Caso contrário, utiliza o processador (CPU).
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Otimização do processamento com GPU, quando disponível.
torch.backends.cudnn.benchmark = True

# Limita a quantidade de threads utilizadas pelo PyTorch.
torch.set_num_threads(1)


# ============================================================
# 4. CARREGAMENTO INDIVIDUAL DOS MODELOS
# ============================================================

def carregar_modelo(nome):

    # Monta o caminho do arquivo de pesos correspondente à anomalia.
    # Exemplo: models/modelo_LAFB.pth
    caminho = os.path.join(MODELO_DIR, f"modelo_{nome}.pth")

    print(f"[CARREGANDO MODELO] {nome} | Caminho: {caminho}")

    # Inicializa a arquitetura ResNet18 sem pesos pré-treinados.
    model = models.resnet18(weights=None)

    # Obtém a quantidade de características da última camada original.
    nf = model.fc.in_features

    # Substitui a camada final da ResNet18 por uma camada
    # com uma única saída, utilizada para classificação binária.
    model.fc = nn.Linear(nf, 1)

    # Carrega os pesos treinados correspondentes à anomalia.
    try:
        state_dict = torch.load(caminho, map_location=device)
        print(f"[OK] State dict carregado para {nome}")

    except Exception as e:
        print(f"[ERRO] Falha ao carregar modelo {nome}: {e}")

    # Aplica os pesos carregados à arquitetura da rede neural.
    model.load_state_dict(state_dict)

    # Coloca o modelo em modo de avaliação e o transfere
    # para o dispositivo disponível (GPU ou CPU).
    model.eval().to(device)

    return model


# Dicionário que armazenará os nove modelos carregados.
modelos = {}


# ============================================================
# 5. CARREGAMENTO DE TODOS OS MODELOS NA INICIALIZAÇÃO DA API
# ============================================================

# Executa esta função automaticamente quando a API é iniciada.
@app.on_event("startup")
def carregar_todos_os_modelos():

    global modelos

    print("\n=== INICIANDO CARREGAMENTO DOS MODELOS ===")

    # Percorre as anomalias cadastradas em ANOMALIAS_INFO
    # e carrega o modelo correspondente a cada uma delas.
    modelos = {
        nome: carregar_modelo(nome)
        for nome in ANOMALIAS_INFO.keys()
    }

    print("=== TODOS OS MODELOS FORAM CARREGADOS ===\n")


# ============================================================
# 6. PRÉ-PROCESSAMENTO DAS IMAGENS
# ============================================================

# Define as transformações aplicadas às imagens antes de serem
# enviadas para a rede neural.
transform = transforms.Compose([

    # Converte a imagem em um tensor PyTorch.
    transforms.ToTensor(),

    # Normaliza os canais RGB utilizando os valores definidos
    # na configuração de pré-processamento.
    transforms.Normalize(
        [0.485, 0.456, 0.406],
        [0.229, 0.224, 0.225]
    )
])


# ============================================================
# 7. MONTAGEM DO CANVAS 224x224
# ============================================================

def montar_canvas_224(cortes, size=224):

    # Quantidade de derivações utilizadas para montar a imagem.
    n = len(cortes)

    print(f"[DEBUG] Montando canvas | cortes recebidos: {n}")

    # Caso nenhum corte seja recebido, retorna uma imagem branca.
    if n == 0:
        print("[ALERTA] Nenhum corte recebido, retornando imagem branca.")
        return Image.new("RGB", (size, size), (255,255,255))

    # Calcula a altura destinada a cada corte.
    slot_h = size // n

    # Cria uma imagem branca de tamanho 224x224 pixels.
    canvas = Image.new("RGB", (size, size), (255,255,255))

    # Coordenada vertical inicial para posicionamento dos cortes.
    y = 0

    # Percorre os cortes recebidos.
    for i, im in enumerate(cortes):

        print(f"[DEBUG] Redimensionando corte {i+1}/{n}")

        # Redimensiona cada derivação para ocupar toda a largura
        # e a altura calculada para sua posição no canvas.
        resized = im.resize((size, slot_h), Image.BILINEAR)

        # Insere o corte na imagem final.
        canvas.paste(resized, (0, y))

        # Atualiza a posição vertical para o próximo corte.
        y += slot_h

    print("[DEBUG] Canvas montado com sucesso.")

    return canvas


# ============================================================
# 8. CONTROLE DE SALVAMENTO DOS ARQUIVOS DE DEBUG
# ============================================================

# Controla se um exemplo de canvas já foi salvo durante a execução.
# Evita salvar repetidamente o mesmo tipo de arquivo.
DEBUG_SALVO = False


# ============================================================
# 9. ENDPOINT DE ANÁLISE DO ELETROCARDIOGRAMA
# ============================================================

# Endpoint responsável por receber uma imagem de ECG,
# processar suas derivações e executar os modelos de IA.
#
# Método HTTP: POST
# Rota: /analisar
#
# O arquivo é recebido através de um formulário multipart/form-data.
@app.post("/analisar")
async def analisar(file: UploadFile = File(...)):

    # Lê o conteúdo da imagem enviada pelo frontend.
    conteudo = await file.read()

    print(f"[DEBUG] Arquivo recebido: {len(conteudo)} bytes")


    # --------------------------------------------------------
    # 9.1. SALVAMENTO DA IMAGEM RECEBIDA PARA DEBUG
    # --------------------------------------------------------

    # Cria o diretório de depuração caso ainda não exista.
    os.makedirs("debug_input", exist_ok=True)

    # Salva a imagem original recebida pela API.
    with open("debug_input/input.jpg", "wb") as f:
        f.write(conteudo)

    print("[DEBUG] Imagem salva em debug_input/input.jpg")


    # --------------------------------------------------------
    # 9.2. ABERTURA E CONVERSÃO DA IMAGEM
    # --------------------------------------------------------

    # Converte o conteúdo recebido em uma imagem RGB,
    # formato utilizado nas etapas seguintes do processamento.
    try:
        img = Image.open(io.BytesIO(conteudo)).convert("RGB")

        print("[DEBUG] Imagem aberta com sucesso.")

    except Exception as e:
        print("[ERRO] Falha ao abrir imagem:", e)

        return {"erro": "Imagem inválida ou corrompida."}


    # --------------------------------------------------------
    # 9.3. EXTRAÇÃO DAS 12 DERIVAÇÕES DO ECG
    # --------------------------------------------------------

    print("[DEBUG] Iniciando extração das derivações...")

    try:

        # Executa a função responsável por dividir a imagem
        # do eletrocardiograma em suas derivações individuais.
        todas_deriv = extrair_derivacoes_por_template(img)

        print(f"[DEBUG] Derivações extraídas: {list(todas_deriv.keys())}")

    except Exception as e:
        print("[ERRO] Falha na extração de derivações:", e)

        return {"erro": "Erro ao cortar as derivações."}


    # Dicionário que armazenará as probabilidades previstas
    # individualmente por cada modelo de classificação.
    resultados = {}


    # --------------------------------------------------------
    # 9.4. EXECUÇÃO DOS MODELOS DE INTELIGÊNCIA ARTIFICIAL
    # --------------------------------------------------------

    # inference_mode desativa o cálculo de gradientes,
    # reduzindo o consumo de memória durante as predições.
    with torch.inference_mode():

        # Percorre cada anomalia e suas respectivas derivações.
        for sigla, derivs in ANOMALIAS_INFO.items():

            print(f"\n[PROCESSANDO] {sigla} | precisa das derivações: {derivs}")

            # Seleciona somente os cortes necessários
            # para a análise da anomalia atual.
            cortes = [todas_deriv[d] for d in derivs if d in todas_deriv]

            print(f"[DEBUG] Cortes encontrados: {len(cortes)}")

            # Informa quando alguma derivação necessária não foi encontrada.
            if len(cortes) != len(derivs):
                print(f"[AVISO] Nem todas as derivações necessárias foram encontradas para {sigla}")

            # Caso nenhum corte seja encontrado, registra probabilidade zero
            # e passa para a próxima anomalia.
            if not cortes:
                print(f"[SKIP] {sigla} sem cortes → prob = 0")

                resultados[sigla] = 0.0

                continue


            # ------------------------------------------------
            # 9.5. PREPARAÇÃO DA IMAGEM PARA O MODELO
            # ------------------------------------------------

            print("[DEBUG] Montando canvas 224...")

            # Combina as derivações necessárias em uma única imagem
            # com resolução de 224x224 pixels.
            montada_224 = montar_canvas_224(cortes)


            # ------------------------------------------------
            # 9.6. SALVAMENTO DE UM EXEMPLO PARA DEBUG
            # ------------------------------------------------

            # Salva somente o primeiro canvas gerado durante a execução,
            # permitindo visualizar a imagem utilizada pela rede neural.
            global DEBUG_SALVO

            if not DEBUG_SALVO:

                os.makedirs("debug_cortes", exist_ok=True)

                print("[DEBUG] Salvando exemplo de corte em debug_cortes/exemplo_corte.png")

                montada_224.save("debug_cortes/exemplo_corte.png")

                DEBUG_SALVO = True


            # ------------------------------------------------
            # 9.7. TRANSFORMAÇÃO DA IMAGEM EM TENSOR
            # ------------------------------------------------

            print("[DEBUG] Aplicando transform...")

            # Aplica a normalização, adiciona a dimensão do lote
            # e transfere o tensor para GPU ou CPU.
            x = transform(montada_224).unsqueeze(0).to(device)


            # ------------------------------------------------
            # 9.8. PREDIÇÃO DA ANOMALIA
            # ------------------------------------------------

            print("[DEBUG] Fazendo predição com o modelo...")

            try:

                # Executa o modelo correspondente à anomalia atual.
                # A função sigmoid converte a saída em uma probabilidade
                # entre 0 e 1.
                prob = torch.sigmoid(modelos[sigla](x)).item()

                print(f"[RESULTADO] {sigla} → {prob:.4f}")

            except Exception as e:

                print(f"[ERRO] Falha ao prever {sigla}: {e}")

                # Em caso de falha na predição, registra probabilidade zero.
                prob = 0.0

            # Armazena a probabilidade com quatro casas decimais.
            resultados[sigla] = round(prob, 4)


    # ========================================================
    # 10. IDENTIFICAÇÃO DAS ANOMALIAS ACIMA DO LIMIAR
    # ========================================================

    # Seleciona as anomalias cuja probabilidade prevista
    # é igual ou superior a 50%.
    positivos = [
        {
            # Sigla utilizada internamente pelo modelo.
            "sigla": s,

            # Nome completo da anomalia.
            "nome": NOMES_COMPLETOS.get(s, s),

            # Probabilidade prevista pelo modelo.
            "probabilidade": resultados[s]

        }
        for s in resultados if resultados[s] >= 0.5
    ]


    # ========================================================
    # 11. FINALIZAÇÃO E RETORNO DOS RESULTADOS
    # ========================================================

    print("\n=== FINALIZADO ===")

    print("[DEBUG] Anomalias positivas:", positivos)

    # Retorna ao frontend:
    # 1. As probabilidades de todas as anomalias analisadas.
    # 2. As anomalias que atingiram o limiar de 50%.
    return {
        "probabilidades_por_anomalia": resultados,
        "diagnosticos_acima_de_50": positivos
    }
