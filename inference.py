class InferenceEngine:
    def __init__(self, kb):
        self.kb = kb

    def forward_chain(self):
        inferred = True

        while inferred:
            inferred = False

            for condition, conclusion in self.kb.rules:
                if condition in self.kb.facts and conclusion not in self.kb.facts:
                    self.kb.facts.add(conclusion)
                    inferred = True

    def query(self, goal):
        self.forward_chain()

        if goal in self.kb.facts:
            return True
        return False