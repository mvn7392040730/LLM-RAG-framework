class AgentState:

    def __init__(self, question):
        self.question = question
        self.steps = []
        self.observations = []
        self.final_answer = None