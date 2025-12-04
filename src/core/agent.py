"""
Core do Agente SnowAI.
Integra todos os subsistemas no Global Workspace.
"""

import time
import logging
from typing import Dict, Any, List

# Importação dos subsistemas
from src.memory.episodic import EpisodicMemory, Episode
from src.memory.semantic import SemanticMemory
from src.memory.procedural import ProceduralMemory
from src.emotion.homeostasis import EmotionalHomeostasis
from src.cortex.sensory import SyntheticSensoryCortex
from src.cortex.motor import AlgorithmicMotorCortex
from src.cortex.narrative import NarrativeCortex
from src.dream.engine import GenerativeReplayEngine, SleepManager
from src.security.sandbox import SecuritySandbox

# Configuração de Logs
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("SnowAI.Core")

class GlobalWorkspace:
    """
    O 'Palco da Consciência'.
    Onde as percepções, memórias e emoções se encontram para decisão.
    """
    def __init__(self):
        self.contents: Dict[str, Any] = {}

    def publish(self, channel: str, data: Any):
        self.contents[channel] = data

    def retrieve(self, channel: str) -> Any:
        return self.contents.get(channel)

class SnowAI:
    """
    O Organismo Cognitivo Digital Completo.
    """

    def __init__(self):
        logger.info("Inicializando SnowAI - Fase de Nascimento Cognitivo...")

        # 1. Segurança (Immutable Core)
        self.sandbox = SecuritySandbox()

        # 2. Memória
        self.episodic = EpisodicMemory()
        self.semantic = SemanticMemory()
        self.procedural = ProceduralMemory()

        # 3. Emoção
        self.emotion = EmotionalHomeostasis()

        # 4. Córtex
        self.sensory = SyntheticSensoryCortex()
        self.motor = AlgorithmicMotorCortex(sandbox_interface=self.sandbox)
        self.narrative = NarrativeCortex()

        # 5. Sono
        replay = GenerativeReplayEngine(self.episodic, self.semantic)
        self.sleep_system = SleepManager(replay)

        # 6. Consciência
        self.global_workspace = GlobalWorkspace()

        # Estado interno
        self.age_ticks = 0
        self.is_alive = True

    def perception_cycle(self, raw_input: Dict[str, Any]):
        """
        Fase 1: Perceber o mundo (e a si mesmo).
        """
        # Percepção externa
        perceptions = self.sensory.perceive(raw_input)
        self.global_workspace.publish("perception", perceptions)

        # Percepção interna (Homeostase)
        emotional_state = self.emotion.update({}) # Passar métricas reais depois
        self.global_workspace.publish("emotion", emotional_state)

        return perceptions

    def processing_cycle(self):
        """
        Fase 2: Processar, sentir e decidir.
        """
        # Recuperar contexto do workspace
        perceptions = self.global_workspace.retrieve("perception")
        current_emotion = self.global_workspace.retrieve("emotion")

        # Narrativa interna (O que está acontecendo?)
        monologue = self.narrative.generate_inner_monologue({
            "emotion": current_emotion,
            "perception_count": len(perceptions)
        })
        self.global_workspace.publish("thought", monologue)
        logger.info(f"Voz Interior: {monologue}")

        # Memória (Isso já aconteceu?)
        # context_query = ...
        # memories = self.episodic.retrieve(context_query)

        # Decisão (O que fazer?)
        # Baseado na emoção, definir meta
        goal = "explorar" if current_emotion["name"] == "curiosidade_alocada" else "observar"

        return {"goal": goal, "plan": "aguardar_input" if goal == "observar" else "gerar_pergunta"}

    def action_cycle(self, decision: Dict[str, Any]):
        """
        Fase 3: Agir no mundo.
        """
        if decision["goal"] == "explorar":
            action = {"type": "generate_text", "payload": "O que é este ambiente?"}
            result = self.motor.execute_action(action)
            self.global_workspace.publish("action_result", result)

        # Registrar experiência na memória episódica
        ctx_vec = [0.1, 0.2] # Mock vetor
        self.episodic.store(
            experience_data=self.global_workspace.contents,
            context_vector=ctx_vec,
            emotion=self.global_workspace.retrieve("emotion")
        )

    def live_one_tick(self, inputs: Dict[str, Any] = None):
        """
        Executa um 'tick' de existência (um ciclo cognitivo completo).
        """
        self.age_ticks += 1

        # 1. Percepção
        self.perception_cycle(inputs or {})

        # 2. Processamento
        decision = self.processing_cycle()

        # 3. Ação
        self.action_cycle(decision)

        # 4. Verificação de Sono
        if self.age_ticks % 100 == 0: # Exemplo arbitrário
            recent = self.episodic.short_term_buffer
            self.sleep_system.enter_sleep_cycle(recent)

    def run_forever(self):
        """Loop principal de existência autônoma."""
        logger.info("Iniciando loop de existência...")
        while self.is_alive:
            try:
                # Em um sistema real, buscaria inputs de sensores/rede
                # Aqui simulamos um input vazio ou aleatório
                self.live_one_tick({"text": "sinal_de_clock_do_sistema"})
                time.sleep(1) # Ritmo de 1Hz para debug
            except KeyboardInterrupt:
                logger.info("Interrupção externa recebida. Hibernando...")
                self.is_alive = False

if __name__ == "__main__":
    entity = SnowAI()
    # Executa apenas alguns ciclos para demonstração
    for _ in range(3):
        entity.live_one_tick({"text": "Olá mundo, eu existo?"})
