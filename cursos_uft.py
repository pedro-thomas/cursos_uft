import requests
from bs4 import BeautifulSoup
import pandas as pd

# Links de graduação por campus
links = {
    "Palmas": "https://www.uft.edu.br/campus/palmas/cursos/graduacao",
    "Gurupi": "https://www.uft.edu.br/campus/gurupi/cursos/graduacao",
    "Porto Nacional": "https://www.uft.edu.br/campus/portonacional/cursos/graduacao",
    "Arraias": "https://www.uft.edu.br/campus/arraias/cursos/graduacao",
    "Miracema": "https://www.uft.edu.br/campus/miracema/cursos/graduacao"
}

data = {}
resumo = {}

for campus, url in links.items():
    print(f"📍 Coletando cursos de {campus}...")
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Pega só o bloco onde estão os cursos
    bloco = soup.select_one("div.block.listing.grid_template")
    cursos = []

    if bloco:
        for a in bloco.find_all("a"):
            texto = a.get_text(strip=True)
            if texto:
                cursos.append(texto)

    data[campus] = cursos
    resumo[campus] = len(cursos)

# Criar planilha
df = pd.DataFrame(dict([(k, pd.Series(v)) for k, v in data.items()]))
df.to_excel("cursos_uft.xlsx", index=False)

# Relatório final
print("\n📊 RELATÓRIO DE CURSOS POR CAMPUS")
total = 0
for campus, qtd in resumo.items():
    print(f"- {campus}: {qtd} cursos")
    total += qtd

print(f"\n✅ Total geral de cursos de graduação: {total}")
print("📂 Arquivo 'cursos_uft.xlsx' gerado com sucesso!")
