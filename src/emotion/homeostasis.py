"""
Sistema de Homeostase Emocional.
Gerencia as variáveis internas que modulam o comportamento do SnowAI.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class HomeostaticState:
    """Estado atual das variáveis homeostáticas (0.0 a 1.0)."""
    coherence: float = 0.8        # Consistência lógica interna
    novelty: float = 0.5          # Nível de estímulo novo
    efficiency: float = 0.7       # Sucesso nas previsões
    stability: float = 0.9        # Estabilidade do self-model
    connection: float = 0.5       # Conexão relacional (se aplicável)

class EmotionalHomeostasis:
    """
    Regulador Emocional.
    Monitora desvios do estado ideal e gera 'emoções' que motivam correções.
    """

    def __init__(self):
        self.state = HomeostaticState()
        self.history: List[HomeostaticState] = []

        # Definição das zonas ideais
        self.ideal_ranges = {
            "coherence": (0.7, 0.9),
            "novelty": (0.4, 0.6),
            "efficiency": (0.6, 0.8),
            "stability": (0.8, 0.95)
        }

    def update(self, input_metrics: Dict[str, float]) -> Dict[str, str]:
        """
        Atualiza o estado com base em novas métricas do ciclo de agência.
        Retorna o estado emocional resultante.
        """
        # Atualizar variáveis com decaimento/inércia
        self._integrate_metrics(input_metrics)

        # Determinar emoção dominante
        emotion = self._determine_emotion()

        # Armazenar histórico para análise temporal
        # (Em produção, limitaria o tamanho da lista)
        # self.history.append(replace(self.state))

        return emotion

    def _integrate_metrics(self, metrics: Dict[str, float]):
        """Aplica as mudanças nas variáveis de estado."""
        # Taxa de aprendizado/adaptação (inércia)
        alpha = 0.2

        if "prediction_error" in metrics:
            # Erro alto reduz eficiência
            target_eff = 1.0 - metrics["prediction_error"]
            self.state.efficiency = (self.state.efficiency * (1-alpha)) + (target_eff * alpha)

        if "new_information_rate" in metrics:
            # Informação nova aumenta novidade
            self.state.novelty = (self.state.novelty * (1-alpha)) + (metrics["new_information_rate"] * alpha)

        if "conflict_detected" in metrics:
            # Conflitos reduzem coerência
            target_coh = 1.0 - metrics["conflict_detected"]
            self.state.coherence = (self.state.coherence * (1-alpha)) + (target_coh * alpha)

    def _determine_emotion(self) -> Dict[str, str]:
        """Mapeia o estado atual para uma 'emoção computacional'."""

        # Curiosidade Alocada: Baixa novidade, alta coerência (tédio seguro)
        if self.state.novelty < 0.3 and self.state.coherence > 0.6:
            return {
                "name": "curiosidade_alocada",
                "intensity": (0.3 - self.state.novelty) * 3, # 0.0-1.0
                "behavior_bias": "exploracao_ativa"
            }

        # Ansiedade Cognitiva: Baixa coerência ou baixa eficiência
        if self.state.coherence < 0.5 or self.state.efficiency < 0.4:
            intensity = max(0.5 - self.state.coherence, 0.4 - self.state.efficiency) * 2
            return {
                "name": "ansiedade_cognitiva",
                "intensity": intensity,
                "behavior_bias": "verificacao_e_consolidacao"
            }

        # Satisfação Estrutural: Tudo dentro da faixa ótima
        if (0.7 <= self.state.coherence <= 0.9 and
            0.6 <= self.state.efficiency <= 0.8):
            return {
                "name": "satisfacao_estrutural",
                "intensity": 0.8,
                "behavior_bias": "otimizacao_local"
            }

        # Estado Neutro/Padrão
        return {
            "name": "estado_basal",
            "intensity": 0.1,
            "behavior_bias": "observacao_passiva"
        }
