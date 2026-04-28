"""
Módulo de memória de curto prazo por sessão.
Armazena as últimas N mensagens de cada session_id em memória RAM.
"""

from collections import defaultdict, deque
from typing import List
import uuid

# Limite de interações mantidas por sessão (1 interação = 1 par user+assistant)
WINDOW_SIZE = 10

# Estrutura: { session_id: deque([ {"role": ..., "content": ...}, ... ]) }
_sessoes: dict = defaultdict(lambda: deque(maxlen=WINDOW_SIZE * 2))


def nova_sessao() -> str:
    """Gera e retorna um novo session_id único."""
    return str(uuid.uuid4())[:8]


def adicionar_mensagem(session_id: str, role: str, content: str) -> None:
    """Adiciona uma mensagem à janela de memória da sessão."""
    _sessoes[session_id].append({"role": role, "content": content})


def obter_historico(session_id: str) -> List[dict]:
    """Retorna o histórico de mensagens da sessão como lista."""
    return list(_sessoes[session_id])


def limpar_sessao(session_id: str) -> None:
    """Remove todas as mensagens de uma sessão (usado no /new)."""
    _sessoes[session_id].clear()


def total_interacoes(session_id: str) -> int:
    """Retorna quantas mensagens estão na janela da sessão."""
    return len(_sessoes[session_id])
