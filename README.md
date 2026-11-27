::: {align="center"}
# ❤️ ECG Analysis App

### Aplicativo móvel para análise de eletrocardiogramas com Inteligência Artificial

```{=html}
<p>
```
`<img src="https://img.shields.io/badge/Ionic-3880FF?style=for-the-badge&logo=ionic&logoColor=white" alt="Ionic">`{=html}
`<img src="https://img.shields.io/badge/Angular-DD0031?style=for-the-badge&logo=angular&logoColor=white" alt="Angular">`{=html}
`<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">`{=html}
`<img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI">`{=html}
`<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" alt="PyTorch">`{=html}
`<img src="https://img.shields.io/badge/Deep%20Learning-8A2BE2?style=for-the-badge" alt="Deep Learning">`{=html}
```{=html}
</p>
```
:::

------------------------------------------------------------------------

## 📌 Sobre o projeto

O **ECG Analysis App** é uma aplicação móvel desenvolvida para permitir
a captura ou seleção de imagens de eletrocardiogramas (ECG) e sua
análise por modelos de Inteligência Artificial.

O projeto foi desenvolvido como parte de um Trabalho de Conclusão de
Curso em Ciência da Computação e tem como objetivo explorar a aplicação
de modelos de aprendizado profundo na identificação de padrões
associados a alterações cardíacas em imagens de eletrocardiogramas.

Após o envio da imagem pelo aplicativo, um backend desenvolvido em
Python com FastAPI realiza o processamento, identifica as derivações do
eletrocardiograma e utiliza modelos de Deep Learning para produzir
estimativas de classificação. Os resultados são enviados ao aplicativo e
apresentados em uma tela específica.

### ✨ Principais funcionalidades

-   📷 Captura de imagens de ECG utilizando a câmera do dispositivo.
-   🖼️ Seleção de imagens de ECG diretamente da galeria.
-   🔍 Pré-visualização da imagem antes do envio.
-   🔗 Comunicação entre aplicativo e backend por meio de API REST.
-   🧩 Processamento e extração das derivações do eletrocardiograma.
-   🧠 Análise utilizando modelos de redes neurais convolucionais.
-   📊 Apresentação dos resultados e das probabilidades estimadas pelos
    modelos.
-   🎯 Identificação de condições com resultados acima do limiar de 50%,
    conforme a implementação atual.

------------------------------------------------------------------------

## 📱 Demonstração do aplicativo

O aplicativo possui uma interface desenvolvida para facilitar a captura,
seleção e análise de imagens de eletrocardiogramas.

### 🏠 Tela inicial

Interface principal do aplicativo, com opções para capturar uma imagem
utilizando a câmera ou selecionar um arquivo da galeria.

![Tela inicial do ECG Analysis App](docs/screenshots/tela-inicial.png)

### 🖼️ Seleção e análise do eletrocardiograma

Após selecionar uma imagem, o aplicativo apresenta uma pré-visualização
antes de iniciar o processamento.

![Seleção e análise do ECG](docs/screenshots/selecao-ecg.png)

### 📊 Resultados da análise

Após o processamento pelo backend e execução dos modelos de Deep
Learning, os resultados são apresentados na tela do aplicativo,
acompanhados das probabilidades estimadas.

![Resultado da análise do ECG](docs/screenshots/resultado-analise.png)

------------------------------------------------------------------------

## 🧰 Tecnologias utilizadas

### 💻 Frontend

  -----------------------------------------------------------------------
  Tecnologia                          Aplicação
  ----------------------------------- -----------------------------------
  Ionic Framework                     Desenvolvimento da interface do
                                      aplicativo.

  Angular                             Estruturação dos componentes,
                                      páginas e navegação.

  TypeScript                          Implementação da lógica do
                                      frontend.

  SCSS                                Estilização das interfaces.

  Capacitor                           Integração entre a aplicação Ionic
                                      e os recursos nativos do
                                      dispositivo Android.
  -----------------------------------------------------------------------

### ⚙️ Backend

  -----------------------------------------------------------------------
  Tecnologia                          Aplicação
  ----------------------------------- -----------------------------------
  Python                              Linguagem utilizada no
                                      processamento e na implementação da
                                      inteligência artificial.

  FastAPI                             Criação da API responsável pela
                                      comunicação entre o aplicativo e os
                                      modelos.

  PyTorch                             Treinamento e execução dos modelos
                                      de Deep Learning.

  Torchvision                         Utilização de arquiteturas e
                                      recursos de visão computacional.

  OpenCV                              Processamento de imagens e extração
                                      das derivações.

  NumPy                               Operações numéricas e manipulação
                                      de matrizes.
  -----------------------------------------------------------------------

### 🧠 Inteligência Artificial

-   Machine Learning.
-   Deep Learning.
-   Redes Neurais Convolucionais (CNN).
-   Arquitetura ResNet18.
-   Classificação de padrões em imagens de eletrocardiogramas.

### 🛠️ Infraestrutura e ferramentas

-   Git e GitHub para versionamento.
-   Visual Studio Code para desenvolvimento.
-   Android Studio para compilação e geração do APK.
-   ngrok para disponibilização temporária do backend durante os testes
    externos.

------------------------------------------------------------------------

## 🏗️ Arquitetura da aplicação

A aplicação foi desenvolvida com separação entre frontend e backend.

O frontend é responsável pela interação com o usuário, enquanto o
backend executa o processamento das imagens e a análise pelos modelos de
inteligência artificial.

### 🔄 Fluxo de funcionamento

1.  👤 O usuário abre o aplicativo.
2.  📷 Seleciona a opção de tirar uma foto ou carregar uma imagem da
    galeria.
3.  🔍 O aplicativo apresenta uma pré-visualização da imagem.
4.  ▶️ O usuário solicita a análise.
5.  📤 O frontend envia a imagem para o backend por meio de uma
    requisição HTTP POST.
6.  ⚙️ O FastAPI recebe o arquivo pelo endpoint `/analisar`.
7.  🧩 O backend processa a imagem e realiza a extração das derivações.
8.  🧠 As imagens processadas são encaminhadas aos modelos de Deep
    Learning.
9.  📈 Os modelos retornam as probabilidades estimadas.
10. 📦 O backend organiza os resultados e os devolve em formato JSON.
11. 📊 O aplicativo apresenta os resultados na tela correspondente.


------------------------------------------------------------------------

### 🗃️ Principais arquivos do backend

  -----------------------------------------------------------------------
  Arquivo ou diretório                Responsabilidade
  ----------------------------------- -----------------------------------
  `main.py`                           Inicialização do FastAPI,
                                      recebimento das imagens,
                                      processamento e execução dos
                                      modelos.

  `extrator.py`                       Extração das derivações do
                                      eletrocardiograma.

  `grade.py`                          Implementação alternativa de
                                      processamento e recorte por grade.

  `gerar_templates.py`                Geração dos recortes utilizados
                                      como templates de referência.

  `anomalias.py`                      Informações e configurações
                                      relacionadas às condições
                                      analisadas.

  `nomes_completos.py`                Associação dos códigos das
                                      condições aos respectivos nomes.

  `models/`                           Armazenamento dos modelos treinados
                                      em formato `.pth`.

  `templates/`                        Imagens de referência utilizadas no
                                      processo de extração.

  `requirements.txt`                  Lista de dependências Python
                                      utilizadas pelo backend.
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 📋 Pré-requisitos

Para executar o projeto localmente, é necessário ter:

-   📦 Node.js e npm.
-   ⚡ Ionic CLI.
-   🐍 Python 3.
-   📥 pip.
-   🌿 Git.
-   💻 Visual Studio Code.
-   🤖 Android Studio, caso deseje compilar e executar a versão Android.
-   ☕ Java JDK compatível com a versão do Android Gradle Plugin
    utilizada pelo projeto.

Também é necessário ter acesso aos arquivos dos modelos de inteligência
artificial presentes no diretório `src/backend/models/`.

------------------------------------------------------------------------

## ⚙️ 1. Configuração e execução do backend

O backend utiliza Python e FastAPI para receber as imagens enviadas pelo
aplicativo e executar o processamento.

### 1.1. 📁 Acessar a pasta do backend

No terminal, entre na raiz do projeto e execute:

``` powershell
cd src/backend
```

### 1.2. 🧪 Criar e ativar um ambiente virtual

É recomendável utilizar um ambiente virtual para isolar as dependências
Python do projeto.

``` powershell
python -m venv venv
```

Ative o ambiente virtual no Windows:

``` powershell
.\venv\Scripts\Activate.ps1
```

### 1.3. ▶️ Iniciar o servidor FastAPI

Ainda dentro de `src/backend`, execute:

``` powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

O servidor ficará disponível localmente em:

``` text
http://127.0.0.1:8000
```

A documentação interativa da API poderá ser acessada em:

``` text
http://127.0.0.1:8000/docs
```

### 1.4. 🔌 Endpoint de análise

O endpoint utilizado pelo aplicativo para enviar a imagem é:

``` http
POST /analisar
```

A documentação interativa do FastAPI permite verificar os endpoints
disponíveis e realizar testes das requisições.

------------------------------------------------------------------------

## 🌐 2. Configuração e execução do frontend

O frontend utiliza Ionic e Angular.

### 2.1. 📁 Abrir a raiz do projeto

Abra um novo terminal no VS Code e retorne à raiz `aplicativo_ECG`.

Se o terminal estiver em `src/backend`, execute:

``` powershell
cd ../..
```

### 2.2. 📦 Instalar as dependências

Execute:

``` powershell
npm install
```

Esse comando instala as dependências declaradas no `package.json`.

### 2.3. ▶️ Iniciar o aplicativo no navegador

Execute:

``` powershell
ionic serve
```

O Ionic iniciará o servidor de desenvolvimento e disponibilizará a
interface no navegador.

A URL local normalmente será:

``` text
http://localhost:8100
```

A porta efetiva será informada no terminal.

------------------------------------------------------------------------

## 🔗 3. Integração entre frontend e backend

A comunicação entre o aplicativo e o backend ocorre por meio de uma API
REST.

O frontend envia a imagem utilizando uma requisição HTTP POST, com o
arquivo no formato `multipart/form-data`.

O backend recebe o arquivo pelo campo `file`, processa a imagem e
retorna os resultados em formato JSON.

### 3.1. ⚙️ Configuração da URL da API

O endereço do backend precisa estar configurado corretamente no
frontend.

O projeto utiliza uma configuração centralizada para o endereço da API,
por meio da constante `API_URL`.

Exemplo ilustrativo:

``` typescript
export const API_URL = 'http://127.0.0.1:8000';
```

O endereço acima é apenas um exemplo para execução local. Utilize o
endereço correspondente ao ambiente em que o backend está sendo
executado.

> **⚠️ Importante:** `127.0.0.1` e `localhost` representam a própria
> máquina ou dispositivo que está executando o aplicativo. Portanto, não
> devem ser utilizados indiscriminadamente quando o aplicativo estiver
> instalado em um celular e o backend estiver em outro computador.

------------------------------------------------------------------------

## 🚇 4. Utilização do ngrok

O ngrok permite criar um endereço público temporário que encaminha as
requisições recebidas para um servidor executado localmente.

Neste projeto, ele pode ser utilizado para permitir que o aplicativo
instalado no celular se comunique com o backend executado no computador,
mesmo quando os dois não utilizam o mesmo endereço local.

### 4.1. 📥 Instalar o ngrok

Acesse o site oficial:

https://ngrok.com/

Crie uma conta e instale o ngrok seguindo as instruções oficiais para
Windows.

### 4.2. 🔐 Configurar o ngrok

Após instalar, autentique o ngrok utilizando o token disponibilizado
pela sua conta.

Consulte as instruções oficiais para configurar o token de autenticação.

> **🔒 Segurança:** não publique seu token no GitHub.

### 4.3. ▶️ Iniciar o backend

Primeiro, inicie o FastAPI na porta 8000:

``` powershell
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Mantenha esse terminal aberto.

### 4.4. 🌍 Criar o túnel

Abra outro terminal e execute:

``` powershell
ngrok http 8000
```

O ngrok apresentará um endereço HTTPS público, semelhante a:

``` text
https://exemplo.ngrok-free.app
```

O endereço acima é fictício. Utilize o endereço gerado na sua própria
sessão.

### 4.5. 🔧 Configurar o endereço no frontend

Copie o endereço HTTPS gerado pelo ngrok e atualize a configuração da
API no frontend.

Exemplo:

``` typescript
export const API_URL = 'https://SEU-ENDERECO.ngrok-free.app';
```

Substitua pelo endereço real apresentado pelo ngrok.

Salve as alterações e execute novamente o aplicativo.

### 4.6. 🧪 Testar a integração

Com o backend e o ngrok ativos:

1.  Acesse o endereço público do ngrok seguido de `/docs`.
2.  Verifique se a documentação do FastAPI está disponível.
3.  Abra o aplicativo.
4.  Selecione uma imagem de ECG.
5.  Solicite a análise.
6.  Verifique se o backend recebe a requisição.
7.  Confira se os resultados são apresentados no aplicativo.

### ⚠️ Cuidados com o ngrok

-   O endereço gratuito pode mudar quando uma nova sessão é iniciada.
-   O computador precisa permanecer ligado.
-   O backend precisa continuar em execução.
-   O túnel precisa permanecer ativo durante os testes.
-   O endereço público permite alcançar o servidor exposto e deve ser
    utilizado com cautela.
-   Não utilize o ngrok como substituto de uma infraestrutura de
    produção.
-   Não envie exames reais identificáveis ou dados pessoais de pacientes
    durante testes públicos.

------------------------------------------------------------------------

## 📲 5. Executar o aplicativo em um dispositivo Android

O projeto utiliza Capacitor para integrar o frontend Ionic com os
recursos nativos do Android.

Para executar a aplicação em um dispositivo físico, é necessário
preparar a plataforma Android.

### 5.1. 🔎 Verificar a plataforma Android

Na raiz do projeto, execute:

``` powershell
npx cap ls
```

Esse comando permite verificar as plataformas reconhecidas pelo
Capacitor.

Se Android ainda não estiver adicionado ao projeto, será necessário
realizar a configuração inicial da plataforma, seguindo a versão do
Capacitor utilizada.

> **Atenção:** não execute `npx cap add android` se a plataforma já
> estiver configurada.

### 5.2. 🏗️ Gerar a versão de produção do frontend

Execute:

``` powershell
ionic build
```

Esse comando compila o frontend e gera os arquivos necessários para a
aplicação.

### 5.3. 🔄 Sincronizar com o Android

Execute:

``` powershell
npx cap sync android
```

Esse comando sincroniza os arquivos compilados e os plugins do Capacitor
com o projeto Android.

### 5.4. 🤖 Abrir o Android Studio

Execute:

``` powershell
npx cap open android
```

O Android Studio será aberto com o projeto Android.

### 5.5. 📱 Executar no celular

Para testar em um dispositivo físico:

1.  Ative as opções de desenvolvedor no Android.
2.  Ative a depuração USB.
3.  Conecte o celular ao computador.
4.  Autorize a depuração quando o dispositivo solicitar.
5.  Aguarde o Android Studio reconhecer o aparelho.
6.  Selecione o dispositivo.
7.  Clique em **Run**.

Também é possível utilizar um emulador Android configurado no Android
Studio.

> **⚠️ Atenção:** para testar a comunicação com o backend, mantenha o
> FastAPI e o ngrok ativos e configure a URL pública correta no frontend
> antes de compilar a aplicação.

------------------------------------------------------------------------

## 📦 6. Como gerar o APK

O APK é o arquivo de instalação utilizado para distribuir o aplicativo
em dispositivos Android.

O projeto pode gerar uma versão de teste (`debug`) ou uma versão
assinada para distribuição (`release`).

### 6.1. 🧪 Gerar APK de teste

No Android Studio:

1.  Abra o projeto Android.
2.  Aguarde a sincronização do Gradle.
3.  Acesse o menu **Build**.
4.  Selecione a opção de geração de APKs.
5.  Aguarde a compilação.
6.  Utilize a notificação apresentada pelo Android Studio para localizar
    o arquivo gerado.

O APK de debug normalmente fica em:

``` text
android/app/build/outputs/apk/debug/app-debug.apk
```

Esse arquivo pode ser utilizado para testes em dispositivos Android.
------------------------------------------------------------------------

## 🐙 7. Versionamento e GitHub

O projeto utiliza Git para controle de versão e GitHub para hospedagem
do código-fonte.

**🔗 Repositório:**
[ECG-Analysis-App](https://github.com/JoanaGeronimo/ECG-Analysis-App)

### 7.1. 📥 Clonar o repositório

``` powershell
git clone https://github.com/JoanaGeronimo/ECG-Analysis-App.git
```

Entre na pasta:

``` powershell
cd ECG-Analysis-App
```

### 7.2. 📦 Instalar as dependências do frontend

``` powershell
npm install
```

Configure o ambiente Python do backend seguindo as instruções
anteriores.


------------------------------------------------------------------------

## 🔐 8. Segurança e boas práticas

Algumas práticas são importantes para manter o projeto seguro e
facilitar sua manutenção:

-   🔑 Não publicar senhas, tokens ou credenciais.
-   🗝️ Não armazenar chaves privadas no repositório.
-   📄 Não publicar arquivos `.env` com informações sensíveis.
-   🧹 Manter os arquivos temporários e caches fora do versionamento.
-   🏥 Não disponibilizar exames identificáveis de pacientes.
-   🛡️ Restringir o acesso ao backend quando utilizado fora de um
    ambiente local.
-   🌐 Configurar adequadamente o CORS em ambientes de produção.
-   🔒 Utilizar HTTPS em ambientes externos.
-   📥 Validar os arquivos enviados pela API.
-   🚫 Evitar expor endpoints de processamento sem controles de acesso
    quando houver dados sensíveis.

O uso de ngrok é destinado à comunicação temporária durante
desenvolvimento e testes, não sendo uma solução completa de hospedagem
ou segurança para produção.

------------------------------------------------------------------------

## ⚕️ 9. Limitações e considerações

O projeto possui finalidade acadêmica e experimental.

Os resultados produzidos pelos modelos representam estimativas
computacionais de classificação e não devem ser interpretados
isoladamente como diagnóstico médico.

A aplicação não substitui a avaliação de profissionais de saúde, exames
complementares ou sistemas médicos devidamente validados.

O desempenho dos modelos depende da qualidade das imagens, do
processamento realizado e das características dos dados utilizados no
desenvolvimento e treinamento.

------------------------------------------------------------------------

## 🚀 10. Possíveis evoluções

Como possibilidades de evolução do projeto, podem ser explorados:

-   🧩 Aprimoramento do processamento das imagens.
-   🧠 Avaliação comparativa entre arquiteturas de Deep Learning.
-   🎨 Melhoria da interface e da experiência do usuário.
-   🧪 Implementação de testes automatizados.
-   🐳 Containerização do backend com Docker.
-   ☁️ Implantação do backend em ambiente de nuvem.
-   🔐 Implementação de autenticação e controle de acesso.
-   📈 Monitoramento e observabilidade da aplicação.
-   📚 Ampliação da documentação técnica.
-   🔬 Validação dos modelos em bases de dados independentes.

------------------------------------------------------------------------

## 👩‍💻 Autoria
Joana Alessandra Rodrigues Horta Geronimo

Projeto desenvolvido como Trabalho de Conclusão de Curso em Ciência da Computação.

**🔗 Repositório:**
[JoanaGeronimo/ECG-Analysis-App](https://github.com/JoanaGeronimo/ECG-Analysis-App)

------------------------------------------------------------------------

::: {align="center"}
❤️ **ECG Analysis App**

*Inteligência Artificial aplicada à análise de eletrocardiogramas.*

:::
