from .base_agent import BaseAgent

class ReportAgent(BaseAgent):
    def run(self, input_data):
        risks = input_data["risks"]
        report = "合同审查报告\n\n"
        for r in risks:
            report += f"- [{r['level']}] {r['type']}：{r['msg']}\n"
        if not risks:
            report += "未发现明显风险"
        return {"report": report}