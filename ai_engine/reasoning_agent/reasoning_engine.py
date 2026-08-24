class ReasoningEngine:
 """Produces deterministic, bounded local evidence summaries only."""
 def __init__(self,rag=None,tasks=None,context=None,personalization=None,learning=None,max_items=5):self._rag,self._tasks,self._context,self._personalization,self._learning,self._max=rag,tasks,context,personalization,learning,max_items
 def reason(self,query,reasoning_type):
  entries=[];sources=[]
  if self._rag:
   chunks=self._rag.search(query)[:self._max]
   if chunks:entries.extend(f'Knowledge: {x.content[:300]}' for x in chunks);sources.append('local_rag')
  if reasoning_type=='task_recommendation' and self._tasks:
   tasks=[x for x in self._tasks.list() if x.status!='completed'][:self._max]
   if tasks:entries.extend(f'Pending task: {x.title} ({x.priority})' for x in tasks);sources.append('local_tasks')
  if reasoning_type=='context_explanation' and self._context and self._context.list():
   entries.append('Conversation sessions exist locally; only the active bounded context is used in chat.');sources.append('local_conversation_context')
  if self._personalization:
   prefs=[x for x in self._personalization.list() if x.enabled][:self._max]
   if prefs:entries.extend(f'Preference: {x.key}: {x.value}' for x in prefs);sources.append('local_personalization')
  if self._learning:
   learned=[x for x in self._learning.list() if x.enabled][:self._max]
   if learned:entries.extend(f'Feedback: {x.preferred_behavior}' for x in learned);sources.append('local_learning_feedback')
  summary='\n'.join(entries[:self._max]) or 'No relevant local evidence was found. Continue with a general response.'
  return ','.join(sources) or 'none',summary
