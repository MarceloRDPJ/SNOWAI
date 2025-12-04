"""
Córtex Sensorial Sintético.
Processa dados brutos em percepções qualitativas ('qualia' digital).
"""

from typing import Any, Dict, List
import math

class NeuralPatternEngine:
    """Reconhece padrões em dados brutos."""
    def transform(self, data: Any) -> Dict[str, Any]:
        # Simulação: detecta repetição ou estrutura
        return {"pattern_type": "linear", "complexity": 0.5}

class EntropyCalculator:
    """Mede a 'temperatura' da informação (caos vs ordem)."""
    def transform(self, data: str) -> float:
        if not data: return 0.0
        # Simples entropia de Shannon em texto/bytes
        prob = [data.count(x) / len(data) for x in set(data)]
        entropy = -sum(p * math.log2(p) for p in prob)
        return {"entropy_score": entropy}

class SyntheticSensoryCortex:
    """
    Interface primária de percepção.
    """

    def __init__(self):
        self.modalities = {
            'pattern_recognition': NeuralPatternEngine(),
            'signal_temperature': EntropyCalculator(),
            # 'data_texture': StatisticalTextureAnalyzer(),
            # 'temporal_flow': TimeSeriesProcessor()
        }

    def perceive(self, raw_input: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Transforma input bruto (texto, sinais) em percepções estruturadas.
        """
        perceptions = []

        # Se o input for texto
        if "text" in raw_input:
            data = raw_input["text"]

            # Processar através das modalidades disponíveis
            p_pattern = self.modalities['pattern_recognition'].transform(data)
            p_entropy = self.modalities['signal_temperature'].transform(data)

            perceptions.append({
                "source": "text_input",
                "qualia": {
                    "pattern": p_pattern,
                    "entropy": p_entropy
                },
                "raw_content": data
            })

        return perceptions
