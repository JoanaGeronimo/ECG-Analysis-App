// Importa o tipo Routes do Angular, utilizado para definir as rotas da aplicação.
import { Routes } from '@angular/router';

// Define as rotas disponíveis no aplicativo.
export const routes: Routes = [

  {
    // Caminho utilizado para acessar a tela inicial.
    path: 'home',

    // Carrega o componente HomePage sob demanda (lazy loading).
    loadComponent: () => import('./home/home.page').then((m) => m.HomePage),
  },

  {
    // Caminho utilizado para acessar a tela de resultados da análise.
    path: 'resultado',

    // Carrega o componente ResultadoPage sob demanda.
    loadComponent: () => import('./resultado.page').then((m) => m.ResultadoPage), // ROTA ADICIONADA
  },

  {
    // Define o comportamento quando o usuário acessa a raiz do aplicativo.
    path: '',

    // Redireciona automaticamente para a página inicial.
    redirectTo: 'home',

    // Exige que o caminho corresponda exatamente à raiz.
    pathMatch: 'full',
  },

  {
    // Caminho da página de resultados.
    path: 'resultado',

    // Carrega o componente responsável por apresentar os resultados.
    loadComponent: () => import('./resultado.page').then( m => m.ResultadoPage)
  },

];