"""
Memória Semântica.
Grafo de Conhecimento para conceitos e relações abstratas.
"""

import networkx as nx
from typing import List, Dict, Any, Tuple
from datetime import datetime

class SemanticMemory:
    """
    Gerencia o conhecimento estruturado do sistema.
    Baseado em Grafo (NetworkX).
    """

    def __init__(self):
        self.graph = nx.DiGraph() # Grafo direcionado

    def add_concept(self, concept: str, attributes: Dict[str, Any] = None):
        """Adiciona ou atualiza um nó conceitual."""
        if not self.graph.has_node(concept):
            self.graph.add_node(concept, **(attributes or {}), created_at=str(datetime.now()))
        else:
            # Atualiza atributos existentes
            if attributes:
                nx.set_node_attributes(self.graph, {concept: attributes})

    def add_relation(self, subject: str, predicate: str, object_: str, weight: float = 1.0):
        """
        Adiciona uma relação (aresta) entre conceitos.
        Ex: ('gato', 'is_a', 'animal')
        """
        self.add_concept(subject)
        self.add_concept(object_)

        self.graph.add_edge(subject, object_, relation=predicate, weight=weight)

    def get_related_concepts(self, concept: str, relation_type: str = None) -> List[Tuple[str, float]]:
        """Retorna conceitos conectados."""
        if not self.graph.has_node(concept):
            return []

        related = []
        for neighbor in self.graph.neighbors(concept):
            edge_data = self.graph.get_edge_data(concept, neighbor)
            if relation_type and edge_data.get('relation') != relation_type:
                continue
            related.append((neighbor, edge_data.get('weight', 0)))

        # Ordenar por peso
        related.sort(key=lambda x: x[1], reverse=True)
        return related

    def integrate(self, concept: str, supporting_episodes: List[str], confidence: float):
        """
        Integra um novo conceito derivado de múltiplos episódios (generalização).
        """
        self.add_concept(concept, {
            "source_episodes": supporting_episodes,
            "confidence": confidence,
            "is_abstract": True
        })
