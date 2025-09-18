from arquivo_texto import ArquivoTexto

class ArquivoCSV(ArquivoTexto):

	def __init__(self, arquivo: str):
		super().__init__(arquivo=arquivo)
		self.colunas = self.extrair_nome_colunas()

	def extrair_nome_colunas(self):
		return self.conteudo[0].strip().split(',')

	def extrair_coluna(self, indice_coluna: int):
		indice = indice_coluna - 1
		return [linha.strip().split(',')[indice] for linha in self.conteudo[1:]]