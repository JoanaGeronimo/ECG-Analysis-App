// Importa o decorador Component do Angular para definir o componente.
import { Component } from '@angular/core';

// Importa os componentes e recursos do Ionic.
import { IonicModule } from '@ionic/angular';

// Importa o Router para permitir a navegação entre as páginas.
import { Router } from '@angular/router';


// Define o componente responsável por apresentar os resultados da análise.
@Component({
  selector: 'app-resultado', // Identificador do componente.
  templateUrl: './resultado.page.html', // Arquivo HTML da página.
  styleUrls: ['./resultado.page.scss'], // Arquivo de estilos da página.
  standalone: true, // Define o componente como independente.
  imports: [IonicModule] // Módulos utilizados pelo componente.
})
export class ResultadoPage {

  // Armazena os resultados recebidos após a análise do ECG.
  // Cada elemento possui o nome da anomalia e sua probabilidade em porcentagem.
  // A lista começa vazia caso nenhum resultado seja recebido.
  resultados: { nome: string, prob: number }[] = [];


  // Construtor da página.
  // Recebe o Router para permitir a navegação para outras telas.
  constructor(public router: Router) {

    // Recupera os resultados enviados pela página anterior
    // por meio do estado da navegação.
    // Caso não existam resultados, utiliza uma lista vazia.
    this.resultados = history.state.resultados || [];

  }

}