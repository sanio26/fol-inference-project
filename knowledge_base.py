class KnowledgeBase:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def add_fact(self, fact):
        self.facts.add(fact)

    def add_rule(self, condition, conclusion):
        self.rules.append((condition, conclusion))

    def show_knowledge_base(self):
        print("\nFacts in Knowledge Base:")
        for fact in self.facts:
            print("-", fact)

        print("\nRules in Knowledge Base:")
        for condition, conclusion in self.rules:
            print(f"- IF {condition} THEN {conclusion}")