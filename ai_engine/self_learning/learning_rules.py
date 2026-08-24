import re
from ai_engine.self_learning.errors import SensitiveFeedbackError
TYPES={'response_style','coding_style','explanation_style','language_style'}
SENSITIVE=re.compile(r'(password|api[_ -]?key|access[_ -]?token|auth(?:entication)?[_ -]?token|private[_ -]?key|secret|credential)\s*[:=]',re.I)
class LearningRules:
 @staticmethod
 def validate(feedback_type,input_context,preferred_behavior,confidence):
  if feedback_type not in TYPES:raise ValueError('Unsupported feedback type.')
  if not preferred_behavior.strip():raise ValueError('Preferred behavior is required.')
  if not 0<=confidence<=1:raise ValueError('Confidence must be between 0 and 1.')
  if SENSITIVE.search(f'{input_context}: {preferred_behavior}'):raise SensitiveFeedbackError('Sensitive information cannot be stored as learning feedback.')
