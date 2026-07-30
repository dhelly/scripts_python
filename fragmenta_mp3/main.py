import os
from pydub import AudioSegment

def quebrar_audio(caminho_arquivo, minutos_por_pedaco=20, diretorio_saida="pedacos_audio"):
    """
    Quebra um arquivo de áudio grande em pedaços menores.
    """
    # Cria a pasta de saída se ela não existir
    os.makedirs(diretorio_saida, exist_ok=True)
    
    # Extrai o nome do arquivo original e a extensão
    nome_base = os.path.basename(caminho_arquivo)
    nome_sem_ext, extensao = os.path.splitext(nome_base)
    extensao = extensao.replace(".", "") # Remove o ponto (ex: .mp3 -> mp3)
    
    # Se a extensão for vazia ou não suportada nativamente, assume mp3
    if not extensao:
        extensao = "mp3"

    print(f"Carregando o arquivo de áudio (isso pode levar um tempo para arquivos muito grandes)...")
    audio = AudioSegment.from_file(caminho_arquivo)
    
    # O Pydub trabalha com milissegundos
    tamanho_pedaco_ms = minutos_por_pedaco * 60 * 1000
    tamanho_total_ms = len(audio)
    
    print(f"Tamanho total: {len(audio) / 60000:.2f} minutos.")
    print(f"Iniciando o corte em pedaços de {minutos_por_pedaco} minutos...\n")

    # Loop para cortar e exportar cada pedaço
    for i in range(0, tamanho_total_ms, tamanho_pedaco_ms):
        inicio = i
        fim = min(i + tamanho_pedaco_ms, tamanho_total_ms) # Garante que o último pedaço não passe do limite
        
        pedaco = audio[inicio:fim]
        
        # Calcula o número do pedaço (1, 2, 3...)
        numero_pedaco = (i // tamanho_pedaco_ms) + 1
        
        nome_arquivo_saida = f"{nome_sem_ext}_parte{numero_pedaco}.{extensao}"
        caminho_saida = os.path.join(diretorio_saida, nome_arquivo_saida)
        
        print(f"Exportando: {nome_arquivo_saida} ({(fim-inicio)/60000:.2f} min)")
        pedaco.export(caminho_saida, format=extensao)

    print("\nProcesso concluído com sucesso!")

# --- COMO USAR ---
# Substitua 'meu_audio_gigante.mp3' pelo caminho real do seu arquivo
arquivo_alvo = "1_4.mp3" 

# Chama a função cortando de 20 em 20 minutos
quebrar_audio(arquivo_alvo, minutos_por_pedaco=20)