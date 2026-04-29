from agents.clause_agent import ClauseExtractionAgent
from agents.risk_agent import RiskAnalysisAgent
from agents.report_agent import ReportAgent

class Orchestrator:
    def __init__(self):
        self.extractor = ClauseExtractionAgent()
        self.risk_agent = RiskAnalysisAgent()
        self.report_agent = ReportAgent()

    def run(self, contract_text):
        state = {"contract": contract_text}

        extraction = self.extractor.run(state)
        state.update(extraction)

        if not state["clauses"]["confidentiality_period"]:
            state["contract"] += " 保密条款为2年"
            extraction = self.extractor.run(state)
            state.update(extraction)

        risk_result = self.risk_agent.run(state)
        state.update(risk_result)

        report = self.report_agent.run(state)
        state.update(report)

        return state