from ai_engine.reasoning_agent.reasoning_rules import ReasoningRules
def test_reasoning_type_selection():assert ReasoningRules.select_type('plan my tasks')=='task_recommendation'
