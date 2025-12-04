"""
Córtex Motor Algorítmico.
Executa ações no ambiente digital.
"""

from typing import Dict, Any, Optional
import logging

logger = logging.getLogger("SnowAI.Motor")

class AlgorithmicMotorCortex:
    """
    Gerencia a execução de ações (Output).
    """

    def __init__(self, sandbox_interface=None):
        self.sandbox = sandbox_interface # Link para o SecuritySandbox

    def execute_action(self, action_plan: Dict[str, Any]) -> Dict[str, Any]:
        """
        Recebe um plano de ação do Global Workspace e tenta executar.
        """
        action_type = action_plan.get("type")
        payload = action_plan.get("payload")

        logger.info(f"Córtex Motor ativado: {action_type}")

        # Validação via Sandbox (se conectada)
        if self.sandbox:
            result = self.sandbox.execute_with_containment(action_plan, requester="MotorCortex")
            return result

        # Execução direta (fallback/mock)
        return self._dispatch_internal(action_type, payload)

    def _dispatch_internal(self, action_type: str, payload: Any) -> Dict[str, Any]:
        if action_type == "generate_text":
            return {"status": "executed", "output": f"Simulated text: {payload}"}
        elif action_type == "query_memory":
            return {"status": "executed", "data": "memory_result_mock"}

        return {"status": "unknown_action"}
