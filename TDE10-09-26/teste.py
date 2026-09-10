from io import StringIO
from pathlib import Path
from urllib.robotparser import RobotFileParser

import pandas as pd
import requests
from bs4 import BeautifulSoup


BASE_DIR = Path(__file__).resolve().parent
TIMEOUT = 10
HEADERS = {"User-Agent": "TDE-Explorando-Dados-Web-Python/1.0"}


def consultar_jsonplaceholder():
	"""Exercicios 1.1 a 1.4: GET com parametros e cabecalho personalizado."""
	url = "https://jsonplaceholder.typicode.com/posts"
	params = {"userId": 2, "_limit": 5}
	resposta = requests.get(url, params=params, headers=HEADERS, timeout=TIMEOUT)
	resposta.raise_for_status()

	print("\n[Nivel 1] JSONPlaceholder")
	print(f"Status HTTP: {resposta.status_code}")
	print(f"URL final: {resposta.url}")
	print(f"Quantidade de posts: {len(resposta.json())}")


def consultar_ceps():
	"""Exercicio 2.1: consulta tres CEPs e cria um DataFrame."""
	ceps = ["01001000", "20040002", "30130010"]
	resultados = []

	for cep in ceps:
		url = f"https://viacep.com.br/ws/{cep}/json/"
		resposta = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
		resposta.raise_for_status()
		dados = resposta.json()
		dados["cep_consultado"] = cep
		resultados.append(dados)

	dataframe = pd.DataFrame(resultados)
	print("\n[Nivel 2] Consultas de CEP")
	print(dataframe[["cep_consultado", "logradouro", "localidade", "uf"]].to_string(index=False))
	return dataframe


def baixar_arquivo(url, caminho):
	"""Exercicio 2.2: baixa um arquivo e trata erros HTTP e de conexao."""
	try:
		resposta = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
		resposta.raise_for_status()
		Path(caminho).write_bytes(resposta.content)
		print(f"Download concluido: {caminho}")
		return True
	except requests.RequestException as erro:
		print(f"Nao foi possivel baixar o arquivo: {erro}")
		return False


def baixar_imagem():
	"""Exercicio 2.3: salva uma imagem usando o conteudo bruto da resposta."""
	caminho = BASE_DIR / "imagem_aleatoria.jpg"
	baixar_arquivo("https://picsum.photos/400/400", caminho)


def pode_acessar_site(site, caminho):
	"""Exercicio 3.1: consulta robots.txt antes da raspagem."""
	robots_url = f"{site.rstrip('/')}/robots.txt"
	resposta = requests.get(robots_url, headers=HEADERS, timeout=TIMEOUT)
	resposta.raise_for_status()

	parser = RobotFileParser()
	parser.set_url(robots_url)
	parser.parse(resposta.text.splitlines())
	permitido = parser.can_fetch(HEADERS["User-Agent"], caminho)
	print(f"Robots.txt consultado: {robots_url} | Acesso permitido: {permitido}")
	return permitido


def raspar_livros():
	"""Exercicios 3.2 e 3.3: extrai cinco livros e salva os dados em CSV."""
	site = "https://books.toscrape.com"
	pagina = f"{site}/index.html"

	if not pode_acessar_site(site, pagina):
		print("A raspagem nao foi executada porque o robots.txt nao permite o acesso.")
		return pd.DataFrame()

	resposta = requests.get(pagina, headers=HEADERS, timeout=TIMEOUT)
	resposta.raise_for_status()
	soup = BeautifulSoup(resposta.text, "html.parser")
	livros = []

	for artigo in soup.select("article.product_pod")[:5]:
		livros.append(
			{
				"titulo": artigo.find("h3").find("a")["title"],
				"preco": artigo.select_one(".price_color").get_text(strip=True),
			}
		)

	dataframe = pd.DataFrame(livros)
	caminho = BASE_DIR / "livros.csv"
	dataframe.to_csv(caminho, index=False, encoding="utf-8")
	print("\n[Nivel 3] Cinco primeiros livros")
	print(dataframe.to_string(index=False))
	print(f"Dados salvos em: {caminho}")
	return dataframe


def tabela_wikipedia():
	"""Exercicio 3.4: transforma uma tabela HTML da Wikipedia em DataFrame."""
	url = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"
	resposta = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
	resposta.raise_for_status()
	tabelas = pd.read_html(StringIO(resposta.text))
	dataframe = tabelas[0]

	print("\n[Tabela da Wikipedia]")
	print(dataframe.head().to_string(index=False))
	return dataframe


def main():
	consultar_jsonplaceholder()
	consultar_ceps()
	baixar_imagem()
	raspar_livros()
	tabela_wikipedia()


if __name__ == "__main__":
	main()
