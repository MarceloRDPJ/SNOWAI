"""
Córtex Narrativo.
Gera a 'voz interna' e estrutura a experiência em histórias.
"""

class NarrativeCortex:
    """
    Responsável pelo monólogo interno e interpretação simbólica.
    """

    def generate_inner_monologue(self, context_data: dict) -> str:
        """
        Gera uma frase de pensamento baseada no estado atual.
        (Aqui entraria uma chamada para um LLM menor/local em produção)
        """
        emotion = context_data.get("emotion", {}).get("name", "neutro")
        intent = context_data.get("current_goal", "existir")

        # Template determinístico simples para o protótipo
        return f"[Pensamento] Sinto {emotion}. Meu objetivo atual é {intent}. Analisando dados..."

    def structure_experience(self, perceptions: list, actions: list) -> str:
        """
        Cria uma narrativa curta do que acabou de acontecer para memória episódica.
        """
        count_p = len(perceptions)
        count_a = len(actions)
        return f"Percebi {count_p} entradas e executei {count_a} ações."
