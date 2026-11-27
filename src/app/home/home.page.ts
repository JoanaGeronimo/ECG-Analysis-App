// Importa o decorador Component do Angular para definir o componente da página.
import { Component } from '@angular/core';

const API_URL = 'https://freeborn-intermetacarpal-deidre.ngrok-free.dev';

// Importa os componentes e recursos do Ionic.
import { IonicModule } from '@ionic/angular';

// Importa o Router para permitir a navegação entre as páginas do aplicativo.
import { Router } from '@angular/router';

// Importa os recursos da câmera do Capacitor.
// Camera: permite acessar a câmera e a galeria.
// CameraResultType: define o formato do resultado da captura.
// CameraSource: define de onde a imagem será obtida.
import { Camera, CameraResultType, CameraSource } from '@capacitor/camera';

// Importa a função utilizada para registrar ícones no Ionic.
import { addIcons } from 'ionicons';

// Importa os ícones utilizados nos botões da interface.
import { cameraOutline, imageOutline } from 'ionicons/icons';

// Importa recursos comuns do Angular.
import { CommonModule } from '@angular/common';


// Define o componente responsável pela tela inicial do aplicativo.
@Component({
  selector: 'app-home', // Identificador utilizado para referenciar o componente.
  styleUrls: ['./home.page.scss'], // Arquivo responsável pelos estilos da página.
  templateUrl: './home.page.html', // Arquivo responsável pela estrutura visual.
  standalone: true, // Indica que o componente funciona de forma independente.
  imports: [IonicModule, CommonModule] // Módulos utilizados pelo componente.
})
export class HomePage {

  // Armazena o endereço da imagem selecionada para exibição na tela.
  // O valor null indica que nenhuma imagem foi selecionada.
  imagemPreview: string | null = null;

  // Armazena a imagem em formato Blob, utilizado posteriormente no envio ao backend.
  imagemBlob: Blob | null = null;


  // Construtor da página.
  // Recebe o Router para permitir a navegação para a tela de resultados.
  constructor(private router: Router) {

    // Registra os ícones utilizados na interface.
    addIcons({
      'camera-outline': cameraOutline,
      'image-outline': imageOutline
    });

    // Exibe uma mensagem no console quando a página é carregada.
    console.log("🏁 HomePage carregada");
  }


  // ---------- CAPTURA DE IMAGEM PELA CÂMERA ----------

  // Método assíncrono responsável por abrir a câmera do dispositivo
  // e capturar uma fotografia do eletrocardiograma.
  async tirarFoto() {

    console.log("📸 Clicou em tirar foto");

    try {

      // Abre a câmera e configura os parâmetros da captura.
      const foto = await Camera.getPhoto({
        quality: 95, // Define a qualidade da imagem.
        allowEditing: false, // Desativa a edição da imagem após a captura.
        resultType: CameraResultType.Uri, // Retorna a imagem por meio de uma URI.
        correctOrientation: true, // Corrige a orientação da imagem.
        source: CameraSource.Camera // Define a câmera como origem da imagem.
      });

      console.log("📸 Foto capturada:", foto);

      // Verifica se a imagem possui um endereço válido para acesso.
      if (!foto.webPath) {
        console.log("❌ foto.webPath veio undefined");
        return;
      }

      // Armazena o endereço da imagem para exibi-la na tela.
      this.imagemPreview = foto.webPath;
      console.log("🖼️ Preview carregado");

      // Recupera os dados da imagem a partir do endereço retornado pela câmera.
      const resp = await fetch(foto.webPath);

      // Converte a resposta em Blob para permitir o envio ao backend.
      this.imagemBlob = await resp.blob();

      console.log("📦 Blob criado:", this.imagemBlob);

    } catch (e) {

      // Exibe possíveis erros ocorridos durante a captura da imagem.
      console.log("❌ ERRO ao tirar foto:", e);
    }
  }


  // ---------- SELEÇÃO DE IMAGEM PELA GALERIA ----------

  // Método assíncrono responsável por permitir que o usuário
  // escolha uma imagem existente na galeria do dispositivo.
  async escolherImagem() {

    console.log("🖼️ Clicou em escolher imagem");

    try {

      // Abre a galeria e configura a seleção da imagem.
      const foto = await Camera.getPhoto({
        quality: 95, // Define a qualidade da imagem.
        resultType: CameraResultType.Uri, // Retorna a imagem por meio de uma URI.
        correctOrientation: true, // Corrige a orientação da imagem.
        source: CameraSource.Photos // Define a galeria como origem da imagem.
      });

      console.log("🖼️ Imagem escolhida:", foto);

      // Verifica se a imagem possui um endereço válido.
      if (!foto.webPath) {
        console.log("❌ foto.webPath veio undefined");
        return;
      }

      // Armazena o endereço da imagem para exibição na tela.
      this.imagemPreview = foto.webPath;

      // Recupera os dados da imagem a partir do endereço retornado pela galeria.
      const resp = await fetch(foto.webPath);

      // Converte os dados da imagem para Blob.
      this.imagemBlob = await resp.blob();

      console.log("📦 Blob criado:", this.imagemBlob);

    } catch (e) {

      // Exibe possíveis erros durante a seleção da imagem.
      console.log("❌ ERRO ao escolher imagem:", e);
    }
  }


  // ---------- ENVIO DA IMAGEM PARA O BACKEND ----------

  // Método assíncrono responsável por enviar a imagem selecionada
  // para o backend desenvolvido com FastAPI.
  async enviarParaBackend() {

    console.log("🚀 ENVIAR acionado");

    // Verifica se existe uma imagem armazenada para envio.
    if (!this.imagemBlob) {

      console.log("⚠️ Nenhuma imagem selecionada");

      // Informa ao usuário que é necessário selecionar uma imagem.
      alert("Selecione ou tire uma foto antes de enviar.");

      return;
    }

    try {

      // Cria um objeto FormData para transportar a imagem na requisição HTTP.
      const formData = new FormData();

      // Adiciona a imagem ao formulário utilizando o campo "file".
      // Esse nome corresponde ao parâmetro esperado pelo endpoint do FastAPI.
      formData.append("file", this.imagemBlob, "ecg.jpg");

      console.log("📨 Enviando para servidor...");

      // Realiza uma requisição HTTP POST para o endpoint de análise do backend.
      const resp = await fetch(`${API_URL}/analisar`, {        method: "POST", // Define o método HTTP utilizado.
        body: formData, // Envia a imagem no corpo da requisição.
      });

      console.log("🌐 Resposta recebida:", resp);

      // Verifica se a resposta HTTP foi bem-sucedida.
      if (!resp.ok) {

        console.log("❌ ERRO HTTP:", resp.status);

        // Interrompe o processamento em caso de erro na requisição.
        throw new Error(`Erro HTTP ${resp.status}`);
      }

      // Converte a resposta do backend para o formato JSON.
      const data = await resp.json();

      console.log("📩 JSON recebido:", data);

      // Seleciona os diagnósticos cuja probabilidade ultrapassou o limite
      // definido no backend e converte os valores para porcentagem.
      const resultadosConvertidos = data.diagnosticos_acima_de_50.map((item: any) => ({
        nome: item.nome, // Nome completo da anomalia.
        prob: Math.round(item.probabilidade * 1000) / 10 // Probabilidade em porcentagem, com uma casa decimal.
      }));

      console.log("📊 Resultados convertidos:", resultadosConvertidos);

      // Navega para a página de resultados.
      // Os resultados são enviados por meio do estado da navegação.
      this.router.navigate(['/resultado'], {
        state: { resultados: resultadosConvertidos }
      });

    } catch (err) {

      // Registra o erro ocorrido durante o envio ou processamento da resposta.
      console.error("🔥 ERRO NO ENVIO:", err);

      // Apresenta uma mensagem de erro ao usuário.
      alert("⚠ Não consegui conectar ao servidor.");
    }
  }

}