# Stores the intermediate results while performing multi steps agents workflow
class Memory:

    def __init__(self):
        self.data = {}

    def update(self, values):
        self.data.update(values)

    def get(self):
        return self.data