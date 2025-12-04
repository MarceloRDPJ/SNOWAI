"""
Memória Procedural.
Armazena habilidades e 'programas' de execução.
"""

from typing import Callable, Dict, Any

class ProceduralMemory:
    """
    Armazena 'como fazer' as coisas.
    Mapeia intenções/tarefas para funções executáveis ou scripts.
    """

    def __init__(self):
        self.skills: Dict[str, Callable] = {}
        self.skill_metadata: Dict[str, Dict[str, Any]] = {}

    def register_skill(self, name: str, function: Callable, metadata: Dict[str, Any] = None):
        """Registra uma nova habilidade."""
        self.skills[name] = function
        self.skill_metadata[name] = metadata or {}
        self.skill_metadata[name]["usage_count"] = 0
        self.skill_metadata[name]["success_rate"] = 1.0

    def execute_skill(self, name: str, *args, **kwargs) -> Any:
        """Executa uma habilidade registrada."""
        if name not in self.skills:
            raise ValueError(f"Habilidade desconhecida: {name}")

        try:
            result = self.skills[name](*args, **kwargs)

            # Atualiza métricas (reforço simples)
            meta = self.skill_metadata[name]
            meta["usage_count"] += 1
            # Sucesso seria atualizado aqui com base no resultado

            return result
        except Exception as e:
            # Penaliza taxa de sucesso
            meta = self.skill_metadata[name]
            current_rate = meta["success_rate"]
            meta["success_rate"] = current_rate * 0.9 # Decaimento
            raise e
