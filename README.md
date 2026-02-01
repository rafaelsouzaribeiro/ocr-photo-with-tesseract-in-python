# OCR Photo with Tesseract in Python

Configurações e instruções para instalar e executar no Linux (Python 3).

## Requisitos
- Linux com apt
- Python 3

## Instalação (sistema + ambiente Python)
```bash
sudo apt update
sudo apt install -y tesseract-ocr tesseract-ocr-por
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install opencv-python pytesseract numpy notebook
```

## Baixar linguagem (Português)
Crie a pasta `tessdata` (se necessário) e baixe o arquivo:
```bash
mkdir -p tessdata
wget -O tessdata/por.traineddata "https://github.com/tesseract-ocr/tessdata/blob/main/por.traineddata?raw=true"
```

## Executar o projeto
```bash
python3 main.py
```

## Saída
Uma imagem será gerada no diretório raiz:
- `select-text_boxes.png`

![Select text boxes](select-text_boxes.png)