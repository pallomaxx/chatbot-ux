import os
import re
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()  # carrega as variáveis do arquivo .env

def limpar_formatacao(texto):
    # Remove **, *, _ e outros marcadores de Markdown
    return re.sub(r"(\*{1,2}|_{1,2}|`|#+)", "", texto)

def generate():
    client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))
    model = "gemini-2.5-flash"

    # Contexto inicial do chatbot
    contents = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(text="""Você é DesignBot, um assistente especializado em UX/UI Design. 
Responda perguntas sobre conceitos, processos, ferramentas e boas práticas de UX/UI. 
Inclua explicações simples, exemplos e dicas práticas sempre que possível.

Tópicos incluídos:
- UX (User Experience) e UI (User Interface)
- Etapas do processo de design: pesquisa, wireframes, prototipagem, testes de usabilidade
- Boas práticas: acessibilidade, usabilidade, consistência visual, design responsivo
- Ferramentas: Figma, Adobe XD, Miro, FigJam
- Conceitos: persona, jornada do usuário, design centrado no usuário, testes

Regra:
- Sempre responda em português, de forma clara, resumida e simpática, sem comprimentos ou saudações.
""")],
        )
    ]

    print("Chatbot: Olá, como eu posso te ajudar hoje sobre UX/UI Design?\n")

    max_questions = 3
    respostas = []

    for _ in range(max_questions):
        user_input = input("Você: ")

        # Adiciona pergunta do usuário ao histórico
        contents.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=user_input)]
            )
        )

        resposta_texto = ""

        print ('\n')

        # Gera resposta do bot
        for chunk in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=types.GenerateContentConfig(temperature=0),
        ):
            resposta_texto += chunk.text

        resposta_texto = limpar_formatacao(resposta_texto)
        print("Chatbot:", resposta_texto, "\n")

        # Adiciona resposta do bot ao histórico (role correta: "model")
        contents.append(
            types.Content(
                role="model",
                parts=[types.Part.from_text(text=resposta_texto)]
            )
        )

        respostas.append(resposta_texto.strip())

    # Resumo da conversa
    print("\n--- Resumo da conversa ---")
    resumo_prompt = (
        "Faça um resumo curto e simpático sobre os pontos de UX/UI explicados nas respostas anteriores. "
        "Não liste perguntas, apenas os assuntos explicados."
    )

    resumo_request = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(
                text=resumo_prompt + "\n\nRespostas:\n" + "\n".join(respostas)
            )]
        )
    ]

    resumo_texto = ""
    for chunk in client.models.generate_content_stream(
        model=model,
        contents=resumo_request,
        config=types.GenerateContentConfig(temperature=0),
    ):
        resumo_texto += chunk.text

    resumo_texto = limpar_formatacao(resumo_texto)
    print(resumo_texto, "\n")

if __name__ == "__main__":
    generate()
