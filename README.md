# 🗂️ Organizador Automático da Pasta Downloads

Este projeto foi criado para organizar automaticamente a pasta Downloads, criando subpastas de acordo com a extensão de cada arquivo.

Por exemplo:
- Arquivos `.pdf` vão para a pasta PDF
- Arquivos `.jpg` vão para a pasta jpg
- Arquivos `.xlsx` vão para a pasta xlsx
- E assim por diante!

---

## 🚀 Como funciona
O script percorre todos os arquivos da pasta **Downloads** do usuário e:
1. Identifica a **extensão** do arquivo.
2. Cria uma **subpasta com o nome da extensão** (caso não exista).
3. Move automaticamente o arquivo para a subpasta correspondente.

⚡ O caminho da pasta Downloads é detectado automaticamente, por isso **funciona em qualquer computador Windows** sem precisar alterar o código.

---

## 🛠️ Tecnologias usadas
- **Python 3**
- Biblioteca **shutil**
- Biblioteca **pathlib**

---

## ▶️ Como usar
1. Baixe o arquivo `Organizador.py`
2. Execute o script no terminal com:
   ```bash
   python Organizador.py
