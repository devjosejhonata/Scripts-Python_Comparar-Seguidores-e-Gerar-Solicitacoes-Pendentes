from bs4 import BeautifulSoup

# Caminho do arquivo HTML salvo com as solicitações pendentes
arquivo_html = "Solicitações para seguir pendentes.html"

# Abrir o arquivo HTML
with open(arquivo_html, "r", encoding="utf-8") as f:
    html = f.read()

# Analisar o HTML com BeautifulSoup
soup = BeautifulSoup(html, "html.parser")

# Extrair os nomes de usuário (sem @ e sem vírgula)
usuarios = set()
for a in soup.find_all("a", href=True):
    if "instagram.com" in a["href"]:
        nome = a.text.strip().replace("@", "").replace(",", "")
        if nome:
            usuarios.add(nome)

# Salvar os nomes em um arquivo .txt (um por linha)
with open("solicitacoes_pendentes.txt", "w", encoding="utf-8") as f:
    for nome in sorted(usuarios):
        f.write(nome + "\n")

print("Arquivo 'solicitacoes_pendentes.txt' gerado com sucesso.")
