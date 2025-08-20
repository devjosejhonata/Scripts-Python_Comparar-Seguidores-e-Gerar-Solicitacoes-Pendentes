from bs4 import BeautifulSoup

# Abrir os arquivos HTML exportados pelo Instagram
with open("Seguindo.html", "r", encoding="utf-8") as f:
    seguindo_html = f.read()

with open("Seguidores.html", "r", encoding="utf-8") as f:
    seguidores_html = f.read()

# Analisar o HTML com BeautifulSoup
seguindo_soup = BeautifulSoup(seguindo_html, "html.parser")
seguidores_soup = BeautifulSoup(seguidores_html, "html.parser")

# Extrair nomes de usuários (sem o @)
seguindo = set(a.text.strip() for a in seguindo_soup.find_all("a", href=True) if "instagram.com" in a["href"])
seguidores = set(a.text.strip() for a in seguidores_soup.find_all("a", href=True) if "instagram.com" in a["href"])

# Encontrar quem você segue que não te segue de volta
nao_seguem_de_volta = sorted(seguindo - seguidores)

# Salvar no formato solicitado
with open("nao_seguem_de_volta_formatado.txt", "w", encoding="utf-8") as f:
    for usuario in nao_seguem_de_volta:
        usuario_formatado = f"'https://www.instagram.com/{usuario}',"
        f.write(usuario_formatado + "\n")

print("✅ Arquivo 'nao_seguem_de_volta_formatado.txt' gerado com sucesso.")
