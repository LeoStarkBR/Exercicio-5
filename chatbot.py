"""
Chatbot de atendimento para Clínica Saúde Plena usando Groq e RAG.
Uso:
    python chatbot.py

Comandos disponíveis no chat:
    /new   → inicia nova sessão (apaga histórico)
    /sair  → encerra o chatbot
"""

import os
import sys
from dotenv import load_dotenv
from groq import Groq

import memory
from vector_store import inicializar_banco, buscar_contexto

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    print("Erro: defina GROQ_API_KEY no arquivo .env")
    sys.exit(1)

GROQ_MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """Você é Sofia, a assistente virtual da Clínica Saúde Plena.
Seu papel é responder dúvidas de pacientes de forma clara, simpática e objetiva.

Regras:
- Use APENAS as informações fornecidas no contexto abaixo para responder.
- Se a resposta não estiver no contexto, diga educadamente que não possui essa informação e sugira ligar para a clínica: (11) 3456-7890.
- Nunca invente informações médicas, diagnósticos ou tratamentos.
- Respostas curtas e diretas. Use listas quando ajudar na clareza.
- Fale sempre em português do Brasil."""


def montar_prompt_sistema(contexto: str) -> str:
    if contexto:
        return f"{SYSTEM_PROMPT}\n\n--- CONTEXTO DA CLÍNICA ---\n{contexto}\n---"
    return SYSTEM_PROMPT


def chamar_groq(client: Groq, session_id: str, pergunta: str, contexto: str) -> str:
    historico = memory.obter_historico(session_id)

    mensagens = [{"role": "system", "content": montar_prompt_sistema(contexto)}]
    mensagens.extend(historico)
    mensagens.append({"role": "user", "content": pergunta})

    resposta = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=mensagens,
        temperature=0.3,
        max_tokens=512,
    )
    return resposta.choices[0].message.content.strip()


def imprimir_separador():
    print("─" * 60)


def main():
    print("\n" + "═" * 60)
    print("  Clínica Saúde Plena — Assistente Virtual Sofia")
    print("═" * 60)

    print("\nInicializando banco vetorial...")
    collection = inicializar_banco()

    client = Groq(api_key=GROQ_API_KEY)

    user_id = input("Informe seu nome ou ID de usuário: ").strip() or "paciente"
    session_id = memory.nova_sessao()

    print(f"\nOlá, {user_id}! Sou a Sofia, assistente da Clínica Saúde Plena.")
    print(f"Sessão iniciada: {session_id}")
    print("Digite /new para nova sessão ou /sair para encerrar.\n")
    imprimir_separador()

    while True:
        try:
            pergunta = input(f"\n[{user_id}] Você: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nEncerrando. Até logo!")
            break

        if not pergunta:
            continue

        
        if pergunta.lower() == "/sair":
            print("Sofia: Até logo! Cuide-se bem. 😊")
            break

        if pergunta.lower() == "/new":
            session_id = memory.nova_sessao()
            print(f"Sofia: Nova sessão iniciada ({session_id}). Como posso ajudar?")
            imprimir_separador()
            continue

        # ──────────────────    Fluxo RAG Começa aqui ──────────────────────────────────────────────
        
        contexto = buscar_contexto(collection, pergunta, n_resultados=3)

        # 2. Gera resposta com o LLM
        try:
            resposta = chamar_groq(client, session_id, pergunta, contexto)
        except Exception as e:
            print(f"Sofia: Desculpe, ocorreu um erro ao processar sua pergunta. ({e})")
            continue

        # 3. Salva par de mensagens na memória da sessão
        memory.adicionar_mensagem(session_id, "user", pergunta)
        memory.adicionar_mensagem(session_id, "assistant", resposta)

        print(f"\nSofia: {resposta}")
        print(f"\n  [sessão: {session_id} | interações: {memory.total_interacoes(session_id) // 2}]")
        imprimir_separador()


if __name__ == "__main__":
    main()
