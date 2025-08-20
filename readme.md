# 📌 Automação com Python para Instagram  

Este repositório contém **dois scripts em Python** que desenvolvi para automatizar processos relacionados ao Instagram, utilizando dados exportados diretamente da plataforma.  

O objetivo é facilitar a análise de **seguidores**, **seguidos** e **solicitações de amizade pendentes**, gerando listas organizadas em `.txt`.  

---

## ⚙️ Scripts incluídos  

### 🔹 1. `comparar_instagram.py`  
Este script compara os usuários que você segue com aqueles que te seguem de volta.  

- **Entrada:**  
  - Arquivo `Seguindo.html`  
  - Arquivo `Seguidores.html`  
  *(ambos podem ser baixados na Central de Conta do Instagram > Informações da Conta > Baixar Dados)*  

- **Saída:**  
  - Arquivo `nao_seguem_de_volta_formatado.txt` contendo a lista de perfis que você segue mas que **não te seguem de volta**, já formatados em links clicáveis no estilo:  
    ```
    'https://www.instagram.com/usuario',
    ```

✅ Útil para quem deseja identificar e organizar quem não retribui o follow.  

---

### 🔹 2. `extrair_solicitacoes.py`  
Este script gera uma lista com todos os perfis que receberam uma solicitação sua para seguir, mas que ainda **não aceitaram**.  

- **Entrada:**  
  - Arquivo `Solicitações para seguir pendentes.html`  
  *(também disponível na Central de Conta do Instagram ao exportar dados)*  

- **Saída:**  
  - Arquivo `solicitacoes_pendentes.txt` listando, linha por linha, os nomes de usuário dos perfis que ainda não aceitaram a solicitação.  

✅ Útil para gerenciar e acompanhar solicitações antigas pendentes.  

---

## 📂 Estrutura do Repositório  

- 📦 instagram-automation
- ┣ 📜 comparar_instagram.py
- ┣ 📜 extrair_solicitacoes.py
- ┣ 📜 README.md


---

## 🚀 Como usar  

1. Clone o repositório:  
   ```bash
   git clone https://github.com/seu-usuario/instagram-automation.git
   cd instagram-automation

2. Instale a dependência necessária:

pip install beautifulsoup4

3. Exporte os dados do Instagram (HTMLs) e salve-os na mesma pasta dos scripts.

4. Execute os scripts:
- Para comparar seguidores: python comparar_instagram.py
- Para extrair solicitações pendentes: python extrair_solicitacoes.py

5. Confira os arquivos .txt gerados.

# Tecnologias utilizadas

- Python 3
- BeautifulSoup (bs4) para análise de arquivos HTML

# 🎯 Objetivo

- Estes scripts foram criados com foco em:
- Automação simples de processos repetitivos.
- Organização de dados exportados do Instagram.
- Exercício prático de manipulação de HTML, listas e conjuntos em Python.