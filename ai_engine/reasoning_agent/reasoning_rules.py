TYPES={'knowledge_summary','task_recommendation','preference_aware_explanation','context_explanation'}
class ReasoningRules:
 @staticmethod
 def select_type(query,requested=None):
  if requested in TYPES:return requested
  text=query.lower()
  if 'task' in text or 'plan' in text:return 'task_recommendation'
  if 'prefer' in text or 'style' in text:return 'preference_aware_explanation'
  if 'context' in text or 'earlier' in text:return 'context_explanation'
  return 'knowledge_summary'
