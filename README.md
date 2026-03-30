# 🕒 Sistema de Registro de Ponto Simples (Backend Django)

Este projeto foi desenvolvido como parte do **Trabalho Prático: Desenvolvendo sua Primeira API REST com Django**. O objetivo é criar um sistema funcional de registro de horários para funcionários, utilizando a arquitetura MTV do Django e Django Rest Framework.

## 📝 Sobre o Projeto

### Qual é o tema do seu sistema?
O sistema é uma ferramenta de **Controle de Ponto Eletrônico**. Ele permite que funcionários registrem seus horários de entrada e saída, oferecendo ao administrador uma visão clara e organizada dos registros de jornada de trabalho.

### Quais são as funcionalidades esperadas?
*   **Painel Administrativo:** O administrador pode visualizar, criar, editar e excluir registros de ponto através do Django Admin.
*   **Listagem Geral (API):** Uma rota que retorna todos os pontos registrados no sistema em formato JSON.
*   **Filtro de Entradas (API):** Uma rota específica que filtra e exibe apenas os registros do tipo "Entrada".
*   **Registro Automático:** O sistema captura automaticamente a data e hora do momento do registro.

### Quais serão os dados armazenados?
Os dados são armazenados na entidade `RegistroPonto`, contendo:
*   **Funcionário:** Nome do colaborador (Texto).
*   **Data e Hora:** Momento exato do registro (DateTime).
*   **Tipo de Ponto:** Categoria do registro (Entrada ou Saída), utilizando `choices`.

---

## 🚀 Como Executar o Projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/RaquielRA/registro_ponto.git
