from ai_engine.conversation_context.context_retriever import ContextRetriever
class S:
 def messages(self,x):
  from ai_engine.conversation_context.models import ContextMessage
  return [ContextMessage('user','Java question','x'),ContextMessage('assistant','answer','x')]
def test_bounded_context():assert len(ContextRetriever(S(),1).retrieve('id','Java'))==1
