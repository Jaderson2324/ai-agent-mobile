import os

class AssistantAgent:
    def __init__(self):
        self.name = "Jarvis-Agent"
        print(f"Sistema {self.name} inicializado em modo local.")

    def decide(self, prompt):
        # Aqui entra a lógica que separa "conversa" de "ação"
        if "fazer" in prompt or "executar" in prompt:
            return self.execute_task(prompt)
        else:
            return self.chat_response(prompt)

    def execute_task(self, task):
        return f"Processando ação de forma autónoma: {task}..."

    def chat_response(self, text):
        return f"Entendido. Como assistente sem filtros, aqui está minha análise sobre: {text}"

if __name__ == "__main__":
    agent = AssistantAgent()
    print(agent.decide("quero que voce faca uma pesquisa"))
