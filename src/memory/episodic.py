"""
Memória Episódica.
Armazena experiências vividas com contexto, timestamp e relevância emocional.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Dict, Any, Optional
import uuid
import numpy as np

@dataclass
class Episode:
    """Estrutura de dados de uma memória episódica."""
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = field(default_factory=datetime.now)
    raw_experience: Any = None # Dados perceptivos brutos
    context_vector: Optional[List[float]] = None # Embedding (vetor)
    emotional_state: Dict[str, float] = field(default_factory=dict)
    importance_weight: float = 0.5
    associative_links: List[str] = field(default_factory=list)
    certainty_score: float = 1.0

    def to_dict(self):
        return {
            "id": self.id,
            "timestamp": self.timestamp.isoformat(),
            "emotional_state": self.emotional_state,
            "importance": self.importance_weight
        }

class EpisodicMemory:
    """
    Gerenciador de Memória Episódica.
    Combina armazenamento vetorial (para busca semântica/contextual)
    e armazenamento estruturado.
    """

    def __init__(self):
        self.short_term_buffer: List[Episode] = [] # Buffer recente
        self.long_term_storage: Dict[str, Episode] = {} # Simulação de DB persistente

        # Inicialização do ChromaDB (Mockado para o ambiente se necessário)
        # self.vector_db = chromadb.Client() ...
        self._vector_index = {} # Mock simples de índice vetorial {id: vector}

    def store(self, experience_data: Any, context_vector: List[float], emotion: Dict[str, Any]):
        """
        Armazena um novo episódio.
        """
        # Calcular importância baseada na intensidade emocional
        emotional_intensity = 0.5
        if emotion and isinstance(emotion, dict):
            # Tenta pegar explicitamente a chave 'intensity'
            if "intensity" in emotion:
                emotional_intensity = float(emotion["intensity"])
            else:
                # Se for um dicionário de valores numéricos puros
                numerics = [v for v in emotion.values() if isinstance(v, (int, float))]
                if numerics:
                    emotional_intensity = sum(numerics) / len(numerics)

        episode = Episode(
            raw_experience=experience_data,
            context_vector=context_vector,
            emotional_state=emotion,
            importance_weight=emotional_intensity
        )

        # Adicionar ao buffer
        self.short_term_buffer.append(episode)

        # Simula persistência imediata
        self.long_term_storage[episode.id] = episode
        if context_vector:
            self._vector_index[episode.id] = np.array(context_vector)

        return episode.id

    def retrieve(self, query_vector: List[float], top_k: int = 5) -> List[Episode]:
        """
        Recupera memórias baseadas em similaridade vetorial (Simulado).
        """
        if not self._vector_index:
            return []

        # Cálculo de similaridade de cosseno simples (Mock)
        # Em produção, isso seria feito pelo ChromaDB/Qdrant
        scores = []
        query_np = np.array(query_vector)
        norm_query = np.linalg.norm(query_np)

        for ep_id, vec in self._vector_index.items():
            norm_vec = np.linalg.norm(vec)
            if norm_vec == 0 or norm_query == 0:
                similarity = 0
            else:
                similarity = np.dot(query_np, vec) / (norm_query * norm_vec)
            scores.append((ep_id, similarity))

        # Ordenar e pegar top_k
        scores.sort(key=lambda x: x[1], reverse=True)
        top_ids = [s[0] for s in scores[:top_k]]

        return [self.long_term_storage[tid] for tid in top_ids]

    def consolidate(self):
        """
        Chamado durante o sono para mover do buffer para longo prazo otimizado
        e limpar memórias irrelevantes.
        """
        # Exemplo simples: esvaziar buffer, assumindo que já está no storage
        count = len(self.short_term_buffer)
        self.short_term_buffer = []
        return count
