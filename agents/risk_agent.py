from .base_agent import BaseAgent

class RiskAnalysisAgent(BaseAgent):
    def __init__(self):
        self.knowledge_base = {
            "confidentiality_min_years": 3,
            "penalty_threshold": 0.2
        }

    def run(self, input_data):
        clauses = input_data["clauses"]
        risks = []

        if clauses["confidentiality_period"]:
            years = int(clauses["confidentiality_period"].split()[0])
            if years < self.knowledge_base["confidentiality_min_years"]:
                risks.append({"type": "confidentiality","level": "high","msg": "保密期限不足"})

        if clauses["penalty_rate"] > self.knowledge_base["penalty_threshold"]:
            risks.append({"type": "penalty","level": "high","msg": "违约金比例过高"})

        if clauses["ip_clause"] != "clear":
            risks.append({"type": "ip","level": "medium","msg": "知识产权归属不清"})

        return {"risks": risks}