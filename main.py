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

    #Contexto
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
- Sempre responda em português, de forma clara, resumida, direta e simpática.
""")],
        )
    ]

    print("Chatbot: Olá, como eu posso te ajudar hoje sobre UX/UI Design?\n")

    question_count = 0
    max_questions = 3
    respostas = []

    # Loop para receber perguntas do usuário
    while question_count < max_questions:
        user_input = input("Você: ")
        contents.append(
            types.Content(
                role="user",
                parts=[types.Part.from_text(text=user_input)],
            )
        )

        print('\n')
        
        resposta_texto = "" # variável para armazenar a resposta completa do bot

        for chunk in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=types.GenerateContentConfig(temperature=0),
        ):
            resposta_texto += chunk.text

        # Limpa qualquer formatação Markdown da resposta
        resposta_texto = limpar_formatacao(resposta_texto)
        print("Chatbot:", resposta_texto, "\n")

         # Guarda a resposta para gerar o resumo depois
        respostas.append(resposta_texto.strip())
        question_count += 1

    # Resumo
    print("\n--- Resumo da conversa ---")
    resumo_prompt = (
        "Faça um resumo curto e simpático sobre os pontos de UX/UI explicados nas respostas anteriores. Não liste perguntas, apenas os assuntos explicados."
    )

    resumo_request = [
        types.Content(
            role="user",
            parts=[types.Part.from_text(
                text=resumo_prompt + "\n\nRespostas:\n" + "\n".join(respostas)
            )],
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
