import shutil
from pathlib import Path

pasta_downloads = Path(fr'{Path.home()}\Downloads')
pasta_organizada = Path(fr'{Path.home()}\Downloads\organizado')

for arquivo in pasta_downloads.iterdir(): #Loop para percorrer a pasta download 
    extensao= arquivo.suffix[1:] #Pegar a extensão do arquivo
    if arquivo == pasta_organizada or arquivo.name == 'Organizador.exe' or arquivo.is_dir: # Condições se o arquivo for uma pasta ou ela mesma, o executavel so ignora
        continue
    subpasta = pasta_organizada/extensao  #cria o caminho das subpastas
    if not subpasta.exists():# se ela nao existir cria a pasta
        subpasta.mkdir(exist_ok=True,parents=True)
    destino = subpasta/arquivo.name #destino do arquivo dependendo de sua extensao
    try:
        shutil.move(arquivo,destino)#move
    except Exception as e:
        print(f'Erro ao mover o arquivo {e}')
        