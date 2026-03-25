# 🚀 Quiz Bot Pro

[🇺🇸 English](#-english) | [🇧🇷 Português](#-português)

---

## 🇺🇸 English

A smart, elegant, and fully automated bot that reads your computer screen and finds the correct answers for multiple-choice questions using **Google Gemini** AI.

### ✨ Features
- **Professional Interface (CLI):** Uses the `rich` library to display a colorful and structured terminal interface.
- **Complete Automation:** Takes a screenshot, reasons with cutting-edge AI, and returns the exact correct answer.
- **Auto-Configuration:** Automatically downloads and installs required Python dependencies on the first run. No need to run terminal commands manually.
- **Secure API Key:** Supports loading the API key via environment variables (`.env`) or securely falling back to the built-in configuration.
- **Bilingual Interface:** Detects your operating system language and displays the bot in English or Portuguese automatically.

### 📦 How to Use

#### 1. Requirements
- You need [Python v3.8+](https://www.python.org/downloads/) installed. Make sure to check the `Add to PATH` option during Python installation.

#### 2. Running for the first time
1. Double-click the `quiz_bot.py` file.
2. The bot will realize it's running for the first time, check for missing libraries (like `pyautogui`, `rich`, and `google-generativeai`), and **download/install them automatically**.
3. Once the setup is complete, it will ask you to close the black terminal window and start it again.

#### 3. Using the Bot
1. Open `quiz_bot.py` again. The interactive panel will show up confirming that the AI is connected. Leave this window running in the background.
2. Open your exam, questionnaire, or quiz on the screen so that all options and the question are fully visible.
3. Press `Ctrl` + `Alt` + `Q`.
4. The bot will scan the screen and, within seconds, present a green panel with the **correct answer**.

#### 4. How to Exit
To turn off the bot and release your keyboard shortcuts, switch back to the robot's terminal window and press the `ESC` key or manually close the window by clicking the X.

### 🔑 Gemini API Key Configuration (Advanced)
The API Key is already embedded by default for quick usage. However, best practices recommend using a `.env` file for security.

To use the `.env` file approach, create a file named exactly `.env` inside the same folder as the bot and add the following content:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```
If the file or the variable is not found, it gracefully falls back to the default key embedded in the code.

---

## 🇧🇷 Português

Um robô inteligente, elegante e totalmente automatizado que lê a tela do seu computador e encontra as respostas corretas para questões de múltipla escolha utilizando a inteligência artificial **Google Gemini**.

### ✨ Funcionalidades
- **Interface Profissional (CLI):** Usa a biblioteca `rich` para exibir opções com cores agradáveis e painéis informativos no terminal.
- **Automação Completa:** Lê a tela, raciocina com IA de ponta e devolve a alternativa exata como resposta.
- **Auto-Configuração:** Ele instala todas as dependências do Python por conta própria na primeira execução. Não é necessário digitar comandos no terminal.
- **Segurança da Chave de API:** Suporta a leitura da chave de API através de variável de ambiente (`.env`) ou pela configuração já embutida.
- **Interface Bilíngue:** Detecta o idioma do seu sistema operacional e exibe a interface em Inglês ou Português automaticamente.

### 📦 Como Usar

#### 1. Requisitos
- Você precisa ter o [Python v3.8+](https://www.python.org/downloads/) instalado no seu sistema preenchendo a opção de `Add to PATH` durante a instalação do Python.

#### 2. Execução (Primeira vez)
1. Dê um duplo-clique no arquivo `quiz_bot.py`.
2. Como será a primeira execução, o robô irá identificar as bibliotecas faltantes (como `pyautogui`, `rich` e `google-generativeai`) e fará o **download e instalação automaticamente**.  
3. Quando finalizar a configuração, ele informará para você fechar a janela preta inicial e iniciá-lo novamente dando dois cliques.

#### 3. Utilizando o Robô
1. Com o `quiz_bot.py` devidamente aberto, o painel interativo será exibido informando que a IA está conectada. Deixe essa janela em segundo plano.
2. Posicione a sua prova, questionário ou quiz na tela para que as alternativas estejam totalmente visíveis.
3. Pressione as teclas `Ctrl` + `Alt` + `Q`.
4. O robô vai disparar uma captura de tela e, em poucos instantes, retornará na interface um painel verde com a **resposta correta**.

#### 4. Como Encerrar
Para desativar o robô por completo e liberar seu teclado, basta voltar para o terminal do robô e pressionar a tecla `ESC` ou fechar a janela do terminal manualmente clicando no X.

### 🔑 Configuração da Chave da API Gemini (Avançado)
A chave da API (API Key) já vem embutida no padrão para uso rápido, porém, as melhores práticas sugerem o uso de um arquivo `.env` para segurança.

Para usar o `.env`, crie um arquivo com o exato nome `.env` na mesma pasta onde está o robô e insira o seguinte conteúdo:
```env
GEMINI_API_KEY=sua_chave_secreta_do_gemini_aqui
```
Se o arquivo e as variáveis não forem encontrados, ele recairá para a chave pré-definida no código.

---
*Created to improve your productivity / Criado para melhorar sua produtividade*
