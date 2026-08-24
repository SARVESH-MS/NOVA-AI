import pytest
from ai_engine.personalization.errors import SensitivePreferenceError
from ai_engine.personalization.preference_rules import PreferenceRules

def test_explicit_preference_accepts_response_style():
    PreferenceRules.validate('response_style', 'answer length', 'Use short answers')

def test_secret_preference_is_rejected():
    with pytest.raises(SensitivePreferenceError): PreferenceRules.validate('response_style', 'api key', 'secret=abc')
