class ArquivoTexto(object):
	def __init__(self, arquivo: str):
		self.arquivo = arquivo
		self.conteudo = self.extrair_conteudo()
	
	def extrair_conteudo(self):
		caminho = self.arquivo
		with open(caminho, 'r', encoding='utf-8') as f:
			return f.readlines()

	def extrair_linha(self, numero_linha: int):
		return self.conteudo[numero_linha - 1].strip()



musica = ArquivoTexto('musica.txt')
print(musica.conteudo)