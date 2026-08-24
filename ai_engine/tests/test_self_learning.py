import pytest
from ai_engine.self_learning.errors import SensitiveFeedbackError
from ai_engine.self_learning.learning_rules import LearningRules
def test_feedback_validation():LearningRules.validate('coding_style','coding','Use Java examples',1)
def test_feedback_rejects_secrets():
 with pytest.raises(SensitiveFeedbackError):LearningRules.validate('response_style','','api_key=secret',1)
