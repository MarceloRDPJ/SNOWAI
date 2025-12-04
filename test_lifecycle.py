import unittest
from src.core.agent import SnowAI
from src.security.sandbox import SecuritySandbox

class TestSnowAIBirth(unittest.TestCase):
    def test_initialization(self):
        """Testa se o organismo nasce com todos os órgãos vitais."""
        entity = SnowAI()
        self.assertIsInstance(entity.sandbox, SecuritySandbox)
        self.assertIsNotNone(entity.episodic)
        self.assertIsNotNone(entity.emotion)
        self.assertIsNotNone(entity.sensory)

    def test_cognitive_cycle(self):
        """Testa um ciclo completo de percepção-ação."""
        entity = SnowAI()
        input_data = {"text": "Teste de existência"}

        # Roda um tick
        entity.live_one_tick(input_data)

        # Verifica se percebeu
        perceptions = entity.global_workspace.retrieve("perception")
        self.assertTrue(len(perceptions) > 0)
        self.assertEqual(perceptions[0]["raw_content"], "Teste de existência")

        # Verifica se sentiu emoção
        emotion = entity.global_workspace.retrieve("emotion")
        self.assertIn("name", emotion)

        # Verifica se pensou
        thought = entity.global_workspace.retrieve("thought")
        self.assertIsInstance(thought, str)
        self.assertTrue(len(thought) > 0)

        # Verifica se memorizou
        self.assertTrue(len(entity.episodic.short_term_buffer) > 0)

if __name__ == "__main__":
    unittest.main()
