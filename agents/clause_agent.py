from .base_agent import BaseAgent

class ClauseExtractionAgent(BaseAgent):
    def run(self, input_data):
        text = input_data["contract"]
        clauses = {
            "confidentiality_period": "2 years" if "保密" in text else None,
            "penalty_rate": 0.3 if "违约金30%" in text else 0.1,
            "ip_clause": "unclear" if "知识产权归属不明" in text else "clear"
        }
        return {"clauses": clauses}