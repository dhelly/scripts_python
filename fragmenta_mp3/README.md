# Audio Splitter 🎧✂️

Um script simples e eficiente em Python para fatiar arquivos de áudio grandes em pedaços menores (ex: 20 minutos). Ideal para preparar arquivos pesados para transcrição, pipelines de processamento de NLP ou organização local.

## 🚀 Tecnologias e Ferramentas

* **Python 3**
* **[Pydub](https://github.com/jiaaro/pydub)** - Biblioteca principal para manipulação do áudio.
* **FFmpeg** - Necessário no backend do sistema operacional para processar formatos compactados.
* **[uv](https://github.com/astral-sh/uv)** - Gerenciador de pacotes ultrarrápido (recomendado para o setup do ambiente).
* **Ruff** - Linter e formatter (opcional para desenvolvimento).

## ⚙️ Pré-requisitos (FFmpeg)

O `pydub` requer que o **FFmpeg** esteja instalado no seu sistema para conseguir ler e exportar arquivos não-nativos do Windows (como MP3, M4A, OGG).

* **Linux (Ubuntu/Debian):** `sudo apt install ffmpeg`
* **Mac:** `brew install ffmpeg`
* **Windows:** `winget install ffmpeg`

## 📦 Instalação e Configuração

Para manter seu ambiente global limpo, utilize o `uv` para criar o ambiente virtual e instalar as dependências:

```bash
# 1. Crie o ambiente virtual
uv venv

# 2. Ative o ambiente (Linux/Mac)
source .venv/bin/activate
# No Windows use: .venv\Scripts\activate

# 3. Instale a dependência de áudio
uv pip install pydub
```

## 🛠️ Como usar

1. Coloque o arquivo de áudio alvo na mesma pasta ou copie o caminho absoluto dele.
2. Edite as variáveis no final do arquivo `cortador.py`:
   ```python
   arquivo_alvo = "meu_audio_gigante.mp3" 
   quebrar_audio(arquivo_alvo, minutos_por_pedaco=20)
   ```
3. Execute o script:
   ```bash
   python cortador.py
   ```
Os arquivos fatiados serão exportados automaticamente para uma pasta chamada `pedacos_audio` no mesmo diretório.

## 🧑‍💻 Desenvolvimento e Qualidade de Código

Caso deseje expandir este script no futuro (por exemplo, conectando a orquestradores de ML locais como o Haystack AI), utilize o **Ruff** para garantir a padronização do código:

```bash
uv pip install ruff
ruff check cortador.py
ruff format cortador.py
```

**Nota de configuração (`pyproject.toml`):** 
Se for adicionar um arquivo `pyproject.toml` para configurar as regras do Ruff no repositório, lembre-se de que opções específicas de teste e caminhos de exclusão requerem que os valores sejam informados como uma sequência de array (ex: `["caminho/para/ignorar"]`), e não como strings simples, para que o parser funcione corretamente.