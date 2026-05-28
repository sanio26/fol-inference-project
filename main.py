from knowledge_base import KnowledgeBase
from inference import InferenceEngine


def load_facts(kb):
    with open("facts.txt", "r") as file:
        for line in file:
            fact = line.strip()
            if fact:
                kb.add_fact(fact)


def load_rules(kb):
    with open("rules.txt", "r") as file:
        for line in file:
            rule = line.strip()

            if "=>" in rule:
                condition, conclusion = rule.split("=>")
                kb.add_rule(condition.strip(), conclusion.strip())


def main():
    kb = KnowledgeBase()

    # Load data from files
    load_facts(kb)
    load_rules(kb)

    # Show knowledge base
    kb.show_knowledge_base()

    engine = InferenceEngine(kb)

    print("\n--- FOL Inference System ---")

    query = input("\nEnter your query: ")

    if engine.query(query):
        print(f"\n✅ {query} is TRUE (Inference Successful)")
    else:
        print(f"\n❌ {query} is FALSE (Cannot be Inferred)")


if __name__ == "__main__":
    main()