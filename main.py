from orchestrator import Orchestrator

if __name__ == "__main__":
    contract = "本合同包含违约金30%，知识产权归属不明。"
    orchestrator = Orchestrator()
    result = orchestrator.run(contract)
    print("\n=== 最终报告 ===")
    print(result["report"])