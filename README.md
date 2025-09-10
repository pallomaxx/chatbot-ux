# 🎨 Chatbot UX/UI - DesignBot
DesignBot é um chatbot interativo especializado em UX/UI Design. Ele responde perguntas sobre conceitos, processos, ferramentas e boas práticas de UX/UI.

## Como funciona
- Você faz até 3 perguntas sobre UX/UI.
- O bot responde de forma clara e simples.
- No final das 3 perguntas, ele gera um breve resumo de todos os tópicos abordados.


## Pré-requisitos
- Python 3.11 ou superior.
- Conta no [Google AI Studio](https://studio.google.com/) e chave API do Gemini.
- pip instalado.

## Instalação e execução
1. Clone o repositório:
```bash
git clone https://github.com/pallomaxx/chatbot-ux.git
cd chatbot-ux
```
2. Crie e ative o ambiente virtual:
```bash
python -m venv chatbot
# Windows
chatbot\Scripts\activate
# Linux/Mac
source chatbot/bin/activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Configure sua chave API do Gemini:
- Copie o arquivo de exemplo .env.example para .env:
```bash
# Windows
copy .env.example .env
# Linux/Mac
cp .env.example .env
```
- Abra .env e substitua "sua_chave_aqui" pela sua chave do Google AI Studio.

5. Execute o chatbot:
```bash
python main.py
```


