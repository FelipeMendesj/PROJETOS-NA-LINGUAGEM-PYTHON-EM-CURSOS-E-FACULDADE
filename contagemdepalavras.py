
# Conexão com o Google Drive para leitura de arquivos no Colab

from google.colab import drive
drive.mount('/content/drive')

while True: # Loop para garantir que o arquivo exista e evitar erros de entrada

    nome_arquivo = input("Digite o nome do arquivo (ex: texto.txt): ") # pede o nome do arquivo
    caminho = f'/content/drive/MyDrive/{nome_arquivo}' # monta o caminho automaticamente

    # leitura do arquivo
    try:
        with open(caminho, 'r', encoding='utf-8') as arquivo:
            texto = arquivo.read()
        break
    except FileNotFoundError:
        print("Arquivo não encontrado! Tente novamente.\n")

# CONTAGEM DE PALAVRAS 

palavras = texto.split()
print(f"Número de palavras no arquivo '{nome_arquivo}': {len(palavras)}")
print("Processamento concluído com sucesso!")