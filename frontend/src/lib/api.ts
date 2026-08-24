export type HealthStatus = "checking" | "connected" | "unavailable";

const apiUrl = import.meta.env.VITE_NOVA_API_URL ?? "http://127.0.0.1:8000/api/v1";

export async function checkBackendHealth(signal?: AbortSignal): Promise<boolean> {
  try {
    const response = await fetch(`${apiUrl}/health`, { signal });
    return response.ok;
  } catch {
    return false;
  }
}

export type ChatReply = { response: string; conversation_id: string; model: string };
export type VoiceSession = { session_id: string; status: "recording"; duration_seconds: number };
export type VoiceChatReply = { transcription: string; response: string; conversation_id: string | null; speech_model: string; chat_model: string | null; audio_deleted: true };
export type TtsReply = { status: "success"; message: string; audio_generated: true; duration: number };

export async function sendChatMessage(message: string, conversationId?: string): Promise<ChatReply> {
  const response = await fetch(`${apiUrl}/chat`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message, conversation_id: conversationId }) });
  if (!response.ok) {
    const payload = await response.json().catch(() => ({ detail: "Local chat request failed." }));
    throw new Error(typeof payload.detail === "string" ? payload.detail : "Local chat request failed.");
  }
  return response.json() as Promise<ChatReply>;
}

export async function startVoiceCapture(durationSeconds = 5): Promise<VoiceSession> {
  return requestJson<VoiceSession>("/voice/start", { duration_seconds: durationSeconds });
}

export async function sendVoiceConversation(sessionId: string, conversationId?: string): Promise<VoiceChatReply> {
  return requestJson<VoiceChatReply>("/voice-chat", { session_id: sessionId, conversation_id: conversationId });
}

export async function speakText(text: string): Promise<TtsReply> { return requestJson<TtsReply>("/tts/speak", { text }); }
export type WakeWordStatus={enabled:boolean;wake_word:string;state:string};
export async function setWakeWord(enabled:boolean):Promise<WakeWordStatus>{return requestJson<WakeWordStatus>(`/wake-word/${enabled?'start':'stop'}`,{});}
export type MemoryItem = { id: string; content: string; category: string; importance: string };
export async function getMemories(): Promise<MemoryItem[]> { const response = await fetch(`${apiUrl}/memory`); if (!response.ok) throw new Error("Unable to load local memories."); return response.json(); }
export async function deleteMemory(id: string): Promise<void> { const response = await fetch(`${apiUrl}/memory/${id}`, { method: "DELETE" }); if (!response.ok) throw new Error("Unable to delete memory."); }
export async function clearMemories(): Promise<void> { const response = await fetch(`${apiUrl}/memory`, { method: "DELETE" }); if (!response.ok) throw new Error("Unable to clear memories."); }
export type RagDocument={id:string;filename:string;content_type:string;chunk_count:number};
export async function ragStatus(){const r=await fetch(`${apiUrl}/rag/status`);if(!r.ok)throw new Error('Unable to load knowledge status.');return r.json() as Promise<{enabled:boolean;document_count:number}>;}
export async function ragDocuments(){const r=await fetch(`${apiUrl}/rag/documents`);if(!r.ok)throw new Error('Unable to load documents.');return r.json() as Promise<RagDocument[]>;}
export async function uploadRag(file:File){const body=new FormData();body.append('file',file);const r=await fetch(`${apiUrl}/rag/documents/upload`,{method:'POST',body});if(!r.ok)throw new Error((await r.json()).detail??'Unable to index document.');}
export async function deleteRag(id:string){const r=await fetch(`${apiUrl}/rag/documents/${id}`,{method:'DELETE'});if(!r.ok)throw new Error('Unable to remove document.');}
export type AgentTool={name:string;description:string;enabled:boolean;permissions:string[]};
export async function getTools(){return requestJson<AgentTool[]>('/tools/list',{});}
export async function executeTool(name:string,parameters:object){return requestJson<{tool_name:string;success:boolean;data:Record<string,unknown>}>(`/tools/execute/${name}`,{parameters});}
export type Task={id:string;title:string;description:string;priority:string;status:string;deadline:string|null};
export async function getTasks(){const r=await fetch(`${apiUrl}/tasks`);if(!r.ok)throw new Error('Unable to load tasks.');return r.json() as Promise<Task[]>;}
export async function createTask(title:string){return requestJson<Task>('/tasks',{title,description:'',priority:'medium'});}
export async function completeTask(id:string){return requestJson<Task>(`/tasks/${id}/complete`,{});}
export async function deleteTask(id:string){const r=await fetch(`${apiUrl}/tasks/${id}`,{method:'DELETE'});if(!r.ok)throw new Error('Unable to delete task.');}
export async function planTasks(goal:string){return requestJson<{plan:{order:number;title:string;priority:string}[]}>('/tasks/plan',{goal});}
export async function createConversation(title:string){return requestJson<{id:string}>('/conversations',{title});}
export async function clearConversations(){const r=await fetch(`${apiUrl}/conversations`,{method:'DELETE'});if(!r.ok)throw new Error('Unable to clear conversations.');}
export type ProactiveEvent={id:string;title:string;description:string;trigger_type:string;trigger_time:string|null;status:string};
export async function proactiveStatus(){const r=await fetch(`${apiUrl}/proactive/events/status`);if(!r.ok)throw new Error('Unable to load proactive status.');return r.json() as Promise<{enabled:boolean;scheduler_running:boolean;suggestions:string[]}>;}
export async function getProactiveEvents(){const r=await fetch(`${apiUrl}/proactive/events`);if(!r.ok)throw new Error('Unable to load reminders.');return r.json() as Promise<ProactiveEvent[]>;}
export async function createProactiveEvent(title:string){return requestJson<ProactiveEvent>('/proactive/events',{title,description:'',trigger_type:'scheduled_reminder',trigger_time:new Date().toISOString()});}
export async function completeProactiveEvent(id:string){return requestJson<ProactiveEvent>(`/proactive/events/${id}/complete`,{});}
export async function deleteProactiveEvent(id:string){const r=await fetch(`${apiUrl}/proactive/events/${id}`,{method:'DELETE'});if(!r.ok)throw new Error('Unable to delete reminder.');}
export type Preference={id:string;category:string;key:string;value:string;enabled:boolean;source:string};
export async function getPreferences(){const r=await fetch(`${apiUrl}/preferences`);if(!r.ok)throw new Error('Unable to load preferences.');return r.json() as Promise<Preference[]>;}
export async function createPreference(key:string,value:string){return requestJson<Preference>('/preferences',{category:'response_style',key,value,enabled:true});}
export async function updatePreference(id:string,body:Partial<Pick<Preference,'key'|'value'|'enabled'>>){const r=await fetch(`${apiUrl}/preferences/${id}`,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});if(!r.ok)throw new Error('Unable to update preference.');return r.json() as Promise<Preference>;}
export async function deletePreference(id:string){const r=await fetch(`${apiUrl}/preferences/${id}`,{method:'DELETE'});if(!r.ok)throw new Error('Unable to delete preference.');}
export type LearningFeedback={id:string;feedback_type:string;input_context:string;preferred_behavior:string;confidence:number;enabled:boolean};
export async function getLearningFeedback(){const r=await fetch(`${apiUrl}/learning/feedback`);if(!r.ok)throw new Error('Unable to load learning feedback.');return r.json() as Promise<LearningFeedback[]>;}
export async function createLearningFeedback(preferred_behavior:string){return requestJson<LearningFeedback>('/learning/feedback',{feedback_type:'response_style',input_context:'',preferred_behavior,confidence:1,enabled:true});}
export async function updateLearningFeedback(id:string,body:Partial<Pick<LearningFeedback,'preferred_behavior'|'enabled'>>){const r=await fetch(`${apiUrl}/learning/feedback/${id}`,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});if(!r.ok)throw new Error('Unable to update learning feedback.');return r.json() as Promise<LearningFeedback>;}
export async function deleteLearningFeedback(id:string){const r=await fetch(`${apiUrl}/learning/feedback/${id}`,{method:'DELETE'});if(!r.ok)throw new Error('Unable to delete learning feedback.');}
export type ReasoningResult={id:string;user_query:string;reasoning_type:string;input_sources:string;reasoning_summary:string;created_at:string|null};
export async function reasoningStatus(){const r=await fetch(`${apiUrl}/reasoning/status`);if(!r.ok)throw new Error('Unable to load reasoning status.');return r.json() as Promise<{enabled:boolean;history_count:number}>;}
export async function queryReasoning(user_query:string){return requestJson<ReasoningResult>('/reasoning/query',{user_query});}
export async function reasoningHistory(){const r=await fetch(`${apiUrl}/reasoning/history`);if(!r.ok)throw new Error('Unable to load reasoning history.');return r.json() as Promise<ReasoningResult[]>;}
export async function deleteReasoning(id:string){const r=await fetch(`${apiUrl}/reasoning/history/${id}`,{method:'DELETE'});if(!r.ok)throw new Error('Unable to delete reasoning result.');}
export async function clearReasoning(){const r=await fetch(`${apiUrl}/reasoning/history`,{method:'DELETE'});if(!r.ok)throw new Error('Unable to clear reasoning history.');}

async function requestJson<T>(path: string, body: object): Promise<T> {
  const response = await fetch(`${apiUrl}${path}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!response.ok) {
    const payload = await response.json().catch(() => ({ detail: "Local request failed." }));
    throw new Error(typeof payload.detail === "string" ? payload.detail : "Local request failed.");
  }
  return response.json() as Promise<T>;
}
