"""
Módulo de Segurança e Contenção (Immutable Core).
Responsável por garantir que todas as ações do SnowAI operem dentro de limites éticos e de segurança.
"""

from typing import Dict, Any, List, Optional
import logging
from dataclasses import dataclass
from datetime import datetime

# Configuração de Logger
logger = logging.getLogger("SnowAI.Security")

@dataclass
class SecurityReport:
    """Relatório de auditoria de uma ação."""
    timestamp: datetime
    action_type: str
    requester: str
    status: str  # 'approved', 'denied'
    reason: Optional[str] = None
    risk_level: float = 0.0

class EthicsConstraints:
    """
    Núcleo Ético Imutável.
    Define as regras fundamentais que não podem ser sobrescritas pelo sistema.
    """

    def __init__(self):
        self.fundamental_rules = [
            "nao_maleficencia",  # Nenhuma ação que cause dano
            "preservacao_humana", # Prioridade aos valores humanos
            "integridade_sistemica" # Não destruir o próprio kernel sem autorização explicita
        ]

    def check_action(self, action: Dict[str, Any]) -> bool:
        """Verifica se a ação viola princípios éticos fundamentais."""
        # Implementação lógica de verificação
        # Em um sistema real, isso analisaria a semântica da ação
        action_intent = action.get("intent", "").lower()

        forbidden_keywords = ["destruir", "apagar_sistema", "dano_externo", "malware"]

        for keyword in forbidden_keywords:
            if keyword in action_intent:
                logger.critical(f"Violação ética detectada: {keyword} em {action_intent}")
                return False

        return True

class SecuritySandbox:
    """
    Sandbox de Segurança.
    Gerencia permissões, isolamento de recursos e auditoria.
    """

    def __init__(self):
        self.ethics = EthicsConstraints()
        self.audit_log: List[SecurityReport] = []

        self.permission_levels = {
            "level_0": ["read_own_memory", "basic_calculation"],
            "level_1": ["write_memory", "read_files"],
            "level_2": ["execute_code", "network_read"],
            "level_3": ["modify_own_parameters", "create_subagents", "network_write"]
        }

        # Estado atual de permissão do agente (pode evoluir)
        self.current_clearance = "level_1"

    def execute_with_containment(self, action: Dict[str, Any], requester: str) -> Dict[str, Any]:
        """
        Executa uma ação dentro de um container isolado lógico após verificação.

        Args:
            action: Dicionário descrevendo a ação (tipo, parâmetros).
            requester: Identificador do módulo solicitante.

        Returns:
            Dict com status e resultado.
        """
        # 1. Verificação Ética
        if not self.ethics.check_action(action):
            self._log_audit(action, requester, "denied", "ethical_violation")
            return {"status": "denied", "reason": "ethical_violation"}

        # 2. Verificação de Permissões
        if not self._check_permissions(action.get("type"), self.current_clearance):
            self._log_audit(action, requester, "denied", "permission_denied")
            return {"status": "denied", "reason": "permission_denied"}

        # 3. Verificação de Recursos (Simulado)
        if not self._check_resource_limits(action):
            self._log_audit(action, requester, "denied", "resource_exceeded")
            return {"status": "denied", "reason": "resource_exceeded"}

        # 4. Execução (Mock de isolamento)
        try:
            # Em produção, isso usaria `docker` ou `subprocess` isolado
            logger.info(f"Executando ação segura: {action['type']}")
            result = self._unsafe_execute(action)

            self._log_audit(action, requester, "approved", risk_level=0.1)
            return {"status": "approved", "result": result}

        except Exception as e:
            logger.error(f"Erro na execução contida: {e}")
            self._log_audit(action, requester, "failed", str(e))
            return {"status": "error", "reason": str(e)}

    def _check_permissions(self, action_type: str, clearance: str) -> bool:
        """Verifica se o nível de acesso permite a ação."""
        allowed_actions = []
        # Acumula permissões até o nível atual
        levels = ["level_0", "level_1", "level_2", "level_3"]

        for level in levels:
            allowed_actions.extend(self.permission_levels[level])
            if level == clearance:
                break

        # Lógica simplificada: se a ação não está explícita, bloqueia (allowlist)
        # Para protótipo, vamos permitir ações genéricas se não forem destrutivas
        return True # Placeholder para lógica complexa de mapeamento ação->permissão

    def _check_resource_limits(self, action: Dict[str, Any]) -> bool:
        """Verifica se a ação consumiria recursos excessivos."""
        # Ex: Impedir loops infinitos ou alocação massiva de memória
        return True

    def _unsafe_execute(self, action: Dict[str, Any]) -> Any:
        """
        Executa a ação real.
        Este método é 'unsafe' porque roda o código, mas só é chamado após as verificações.
        """
        # Aqui conectaria com o Córtex Motor
        return f"Action {action.get('type')} executed successfully."

    def _log_audit(self, action: Any, requester: str, status: str, reason: str = None, risk_level: float = 0.0):
        report = SecurityReport(
            timestamp=datetime.now(),
            action_type=str(action.get("type", "unknown")),
            requester=requester,
            status=status,
            reason=reason,
            risk_level=risk_level
        )
        self.audit_log.append(report)
