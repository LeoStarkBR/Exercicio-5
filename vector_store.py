"""
Módulo de banco vetorial (ChromaDB) com funções de RAG.
Responsável por indexar os documentos da clínica e realizar buscas semânticas.
"""

import chromadb
from chromadb.utils import embedding_functions
from knowledge_base import DOCUMENTOS

COLLECTION_NAME = "clinica_saude_plena"
DB_PATH = "./chroma_db"

# Modelo multilíngue leve para embeddings em português
EMBEDDING_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"


def _criar_cliente() -> chromadb.PersistentClient:
    return chromadb.PersistentClient(path=DB_PATH)


def _criar_embedding_function():
    return embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name=EMBEDDING_MODEL
    )


def inicializar_banco() -> chromadb.Collection:
    """
    Cria (ou recupera) a collection no ChromaDB e indexa os documentos
    da base de conhecimento caso ainda não estejam presentes.
    """
    client = _criar_cliente()
    ef = _criar_embedding_function()

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"},
    )

    # Indexa apenas se a collection estiver vazia
    if collection.count() == 0:
        print("Indexando base de conhecimento no ChromaDB...")
        ids = [doc["id"] for doc in DOCUMENTOS]
        textos = [doc["texto"] for doc in DOCUMENTOS]
        metadatas = [{"categoria": doc["categoria"]} for doc in DOCUMENTOS]

        collection.add(ids=ids, documents=textos, metadatas=metadatas)
        print(f"  {len(DOCUMENTOS)} documentos indexados com sucesso.\n")
    else:
        print(f"Base de conhecimento já indexada ({collection.count()} documentos).\n")

    return collection


def buscar_contexto(collection: chromadb.Collection, pergunta: str, n_resultados: int = 3) -> str:
    """
    Busca os documentos mais relevantes para a pergunta do usuário (RAG).
    Retorna uma string com os trechos concatenados para injetar no prompt.
    """
    resultados = collection.query(
        query_texts=[pergunta],
        n_results=n_resultados,
    )

    documentos = resultados.get("documents", [[]])[0]
    metadatas = resultados.get("metadatas", [[]])[0]

    if not documentos:
        return ""

    partes = []
    for doc, meta in zip(documentos, metadatas):
        categoria = meta.get("categoria", "geral").replace("_", " ").capitalize()
        partes.append(f"[{categoria}]\n{doc}")

    return "\n\n".join(partes)
