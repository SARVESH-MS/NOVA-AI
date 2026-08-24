import { FormEvent, useState } from "react";
import { AgentTool, clearConversations, clearMemories, clearReasoning, completeProactiveEvent, completeTask, createConversation, createLearningFeedback, createPreference, createProactiveEvent, createTask, deleteLearningFeedback, deleteMemory, deletePreference, deleteProactiveEvent, deleteRag, deleteReasoning, deleteTask, executeTool, getLearningFeedback, getMemories, getPreferences, getProactiveEvents, getTasks, getTools, LearningFeedback, MemoryItem, planTasks, Preference, proactiveStatus, ProactiveEvent, queryReasoning, ragDocuments, ragStatus, RagDocument, reasoningHistory, reasoningStatus, ReasoningResult, sendChatMessage, sendVoiceConversation, setWakeWord, speakText, startVoiceCapture, Task, updateLearningFeedback, updatePreference, uploadRag } from "../../lib/api";

type Message = { role: "user" | "nova"; content: string };

export function PlaceholderChat() {
  const [messages, setMessages] = useState<Message[]>([{ role: "nova", content: "Hello. I am NOVA, your local text assistant." }]);
  const [input, setInput] = useState("");
  const [conversationId, setConversationId] = useState<string>();
  const [error, setError] = useState<string>();
  const [isLoading, setIsLoading] = useState(false);
  const [voiceState, setVoiceState] = useState<"idle" | "recording" | "transcribing">("idle");
  const [speakingIndex, setSpeakingIndex] = useState<number>();
  const [memories, setMemories] = useState<MemoryItem[]>([]);
  const [wakeState,setWakeState]=useState('off');
  const [documents,setDocuments]=useState<RagDocument[]>([]);const [ragInfo,setRagInfo]=useState('Knowledge base not checked');
  const [tools,setTools]=useState<AgentTool[]>([]);const [toolResult,setToolResult]=useState('No tool executed');
  const [tasks,setTasks]=useState<Task[]>([]);const [taskTitle,setTaskTitle]=useState('');const [taskPlan,setTaskPlan]=useState('');
  const [contextStatus,setContextStatus]=useState('No active context');
  const [proactiveEvents,setProactiveEvents]=useState<ProactiveEvent[]>([]);const [proactiveTitle,setProactiveTitle]=useState('');const [proactiveInfo,setProactiveInfo]=useState('Proactive assistant not checked');
  const [preferences,setPreferences]=useState<Preference[]>([]);const [preferenceKey,setPreferenceKey]=useState('');const [preferenceValue,setPreferenceValue]=useState('');
  const [learningFeedback,setLearningFeedback]=useState<LearningFeedback[]>([]);const [learningText,setLearningText]=useState('');
  const [reasoningText,setReasoningText]=useState('');const [reasoningResults,setReasoningResults]=useState<ReasoningResult[]>([]);const [reasoningInfo,setReasoningInfo]=useState('Reasoning agent not checked');

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const message = input.trim();
    if (!message || isLoading) return;
    setMessages(current => [...current, { role: "user", content: message }]);
    setInput(""); setError(undefined); setIsLoading(true);
    try {
      const reply = await sendChatMessage(message, conversationId);
      setConversationId(reply.conversation_id);
      setMessages(current => [...current, { role: "nova", content: reply.response }]);
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Local chat request failed.");
    } finally { setIsLoading(false); }
  }

  async function speakResponse(text: string, index: number) {
    if (speakingIndex !== undefined) return;
    setError(undefined); setSpeakingIndex(index);
    try { await speakText(text); }
    catch (requestError) { setError(requestError instanceof Error ? requestError.message : "Local speech output failed."); }
    finally { setSpeakingIndex(undefined); }
  }
  async function loadMemories() { try { setMemories(await getMemories()); } catch (e) { setError(e instanceof Error ? e.message : "Unable to load memories."); } }
  async function removeMemory(id: string) { await deleteMemory(id); await loadMemories(); }
  async function toggleWake(){try{const s=await setWakeWord(wakeState==='off');setWakeState(s.state)}catch(e){setError(e instanceof Error?e.message:'Wake word request failed.')}}
  async function loadKnowledge(){try{const [info,docs]=await Promise.all([ragStatus(),ragDocuments()]);setRagInfo(info.enabled?`${info.document_count} indexed documents`:'Knowledge base disabled');setDocuments(docs)}catch(e){setError(e instanceof Error?e.message:'Unable to load knowledge base.')}}
  async function uploadKnowledge(file?:File){if(!file)return;try{await uploadRag(file);await loadKnowledge()}catch(e){setError(e instanceof Error?e.message:'Unable to index document.')}}
  async function loadTools(){try{setTools(await getTools())}catch(e){setError(e instanceof Error?e.message:'Unable to load tools.')}}
  async function runTime(){try{const r=await executeTool('time',{});setToolResult(JSON.stringify(r.data))}catch(e){setError(e instanceof Error?e.message:'Tool failed.')}}
  async function loadTasks(){try{setTasks(await getTasks())}catch(e){setError(e instanceof Error?e.message:'Unable to load tasks.')}}
  async function addTask(){if(!taskTitle.trim())return;await createTask(taskTitle);setTaskTitle('');await loadTasks()}
  async function makePlan(){if(!taskTitle.trim())return;const r=await planTasks(taskTitle);setTaskPlan(r.plan.map(x=>`${x.order}. ${x.title}`).join(' → '))}
  async function newContext(){const r=await createConversation('NOVA conversation');setConversationId(r.id);setContextStatus(`Active: ${r.id.slice(0,8)}`)}
  async function loadProactive(){try{const [status,events]=await Promise.all([proactiveStatus(),getProactiveEvents()]);setProactiveInfo(status.enabled?(status.scheduler_running?'Enabled — local scheduler active':'Enabled'):'Disabled — configure locally to enable');setProactiveEvents(events)}catch(e){setError(e instanceof Error?e.message:'Unable to load reminders.')}}
  async function addProactive(){if(!proactiveTitle.trim())return;try{await createProactiveEvent(proactiveTitle);setProactiveTitle('');await loadProactive()}catch(e){setError(e instanceof Error?e.message:'Unable to create reminder.')}}
  async function loadPreferences(){try{setPreferences(await getPreferences())}catch(e){setError(e instanceof Error?e.message:'Unable to load preferences.')}}
  async function addPreference(){if(!preferenceKey.trim()||!preferenceValue.trim())return;try{await createPreference(preferenceKey,preferenceValue);setPreferenceKey('');setPreferenceValue('');await loadPreferences()}catch(e){setError(e instanceof Error?e.message:'Unable to save preference.')}}
  async function loadLearning(){try{setLearningFeedback(await getLearningFeedback())}catch(e){setError(e instanceof Error?e.message:'Unable to load learning feedback.')}}
  async function addLearning(){if(!learningText.trim())return;try{await createLearningFeedback(learningText);setLearningText('');await loadLearning()}catch(e){setError(e instanceof Error?e.message:'Unable to save feedback.')}}
  async function loadReasoning(){try{const [status,history]=await Promise.all([reasoningStatus(),reasoningHistory()]);setReasoningInfo(status.enabled?`${status.history_count} local reasoning results`:'Reasoning agent disabled');setReasoningResults(history)}catch(e){setError(e instanceof Error?e.message:'Unable to load reasoning.')}}
  async function submitReasoning(){if(!reasoningText.trim())return;try{const result=await queryReasoning(reasoningText);setReasoningResults(current=>[result,...current]);setReasoningText('')}catch(e){setError(e instanceof Error?e.message:'Reasoning query failed.')}}

  async function startVoiceConversation() {
    if (isLoading || voiceState !== "idle") return;
    setError(undefined);
    setVoiceState("recording");
    try {
      const session = await startVoiceCapture(5);
      window.setTimeout(async () => {
        setVoiceState("transcribing");
        try {
          const reply = await sendVoiceConversation(session.session_id, conversationId);
          setConversationId(reply.conversation_id ?? undefined);
          setMessages(current => [...current, { role: "user", content: reply.transcription }, { role: "nova", content: reply.response }]);
        } catch (requestError) {
          setError(requestError instanceof Error ? requestError.message : "Local voice conversation failed.");
        } finally { setVoiceState("idle"); }
      }, Math.ceil(session.duration_seconds * 1000) + 500);
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Unable to start local recording.");
      setVoiceState("idle");
    }
  }

  return (
    <section className="chat-card" aria-label="NOVA local chat">
      {messages.map((message, index) => <div className={`message ${message.role}`} key={`${message.role}-${index}`}><strong>{message.role === "nova" ? "NOVA" : "You"}</strong><p>{message.content}</p>{message.role === "nova" && <button className="speak-button" type="button" onClick={() => void speakResponse(message.content, index)} disabled={speakingIndex !== undefined}>{speakingIndex === index ? "Speaking…" : "🔊 Speak"}</button>}</div>)}
      {isLoading && <div className="message nova"><strong>NOVA</strong><p>Thinking locally…</p></div>}
      {error && <p className="chat-error" role="alert">{error}</p>}
      <button className="voice-button" type="button" onClick={() => void startVoiceConversation()} disabled={isLoading || voiceState !== "idle"}>
        {voiceState === "recording" ? "Recording…" : voiceState === "transcribing" ? "Transcribing…" : "Talk to NOVA"}
      </button>
      <button className="voice-button" type="button" onClick={()=>void toggleWake()}>{wakeState==='off'?'Enable wake word':wakeState==='activated'?'NOVA activated':'Listening for NOVA…'}</button>
      <section className="memory-panel"><div><strong>Memory</strong><button type="button" onClick={() => void loadMemories()}>View saved memories</button><button type="button" onClick={() => void clearMemories().then(loadMemories)}>Clear all</button></div>{memories.map(memory => <p key={memory.id}>{memory.content} <em>{memory.category}</em> <button type="button" onClick={() => void removeMemory(memory.id)}>Delete</button></p>)}</section>
      <section className="memory-panel"><strong>Knowledge Base</strong><button type="button" onClick={()=>void loadKnowledge()}>Status</button><input type="file" accept=".txt,.md,.pdf" onChange={e=>void uploadKnowledge(e.target.files?.[0])}/><p>{ragInfo}</p>{documents.map(d=><p key={d.id}>{d.filename} <em>{d.chunk_count} chunks</em><button type="button" onClick={()=>void deleteRag(d.id).then(loadKnowledge)}>Delete</button></p>)}</section>
      <section className="memory-panel"><strong>Agent Tools</strong><button type="button" onClick={()=>void loadTools()}>Show tools</button><button type="button" onClick={()=>void runTime()}>Run time tool</button><p>{toolResult}</p>{tools.map(t=><p key={t.name}>{t.name} <em>{t.enabled?'enabled':'disabled'}</em></p>)}</section>
      <section className="memory-panel"><strong>Task Planner</strong><button type="button" onClick={()=>void loadTasks()}>View tasks</button><input value={taskTitle} onChange={e=>setTaskTitle(e.target.value)} placeholder="New task or goal"/><button type="button" onClick={()=>void addTask()}>Create</button><button type="button" onClick={()=>void makePlan()}>Generate plan</button><p>{taskPlan}</p>{tasks.map(t=><p key={t.id}>{t.title} <em>{t.priority} / {t.status}</em><button type="button" onClick={()=>void completeTask(t.id).then(loadTasks)}>Complete</button><button type="button" onClick={()=>void deleteTask(t.id).then(loadTasks)}>Delete</button></p>)}</section>
      <section className="memory-panel"><strong>Conversation Context</strong><button type="button" onClick={()=>void newContext()}>New conversation</button><button type="button" onClick={()=>void clearConversations().then(()=>setContextStatus('All conversations cleared'))}>Clear conversations</button><p>{contextStatus}</p></section>
      <section className="memory-panel"><strong>Proactive Assistant</strong><button type="button" onClick={()=>void loadProactive()}>Status & reminders</button><input value={proactiveTitle} onChange={e=>setProactiveTitle(e.target.value)} placeholder="Create local reminder"/><button type="button" onClick={()=>void addProactive()}>Create reminder</button><p>{proactiveInfo}</p>{proactiveEvents.map(event=><p key={event.id}>{event.title} <em>{event.trigger_type} / {event.status}</em>{event.status!=='completed'&&<button type="button" onClick={()=>void completeProactiveEvent(event.id).then(loadProactive)}>Complete</button>}<button type="button" onClick={()=>void deleteProactiveEvent(event.id).then(loadProactive)}>Delete</button></p>)}</section>
      <section className="memory-panel"><strong>Personalization</strong><button type="button" onClick={()=>void loadPreferences()}>View preferences</button><input value={preferenceKey} onChange={e=>setPreferenceKey(e.target.value)} placeholder="Preference, e.g. answer style"/><input value={preferenceValue} onChange={e=>setPreferenceValue(e.target.value)} placeholder="Value, e.g. use short answers"/><button type="button" onClick={()=>void addPreference()}>Add preference</button>{preferences.map(preference=><p key={preference.id}><strong>{preference.key}</strong>: {preference.value} <em>{preference.enabled?'enabled':'disabled'}</em><button type="button" onClick={()=>void updatePreference(preference.id,{enabled:!preference.enabled}).then(loadPreferences)}>{preference.enabled?'Disable':'Enable'}</button><button type="button" onClick={()=>{const value=window.prompt('Edit preference',preference.value);if(value)void updatePreference(preference.id,{value}).then(loadPreferences)}}>Edit</button><button type="button" onClick={()=>void deletePreference(preference.id).then(loadPreferences)}>Delete</button></p>)}</section>
      <section className="memory-panel"><strong>Self Learning</strong><button type="button" onClick={()=>void loadLearning()}>View learned preferences</button><input value={learningText} onChange={e=>setLearningText(e.target.value)} placeholder="Explicit feedback, e.g. explain errors first"/><button type="button" onClick={()=>void addLearning()}>Add feedback</button>{learningFeedback.map(item=><p key={item.id}>{item.preferred_behavior} <em>{item.enabled?'enabled':'disabled'}</em><button type="button" onClick={()=>void updateLearningFeedback(item.id,{enabled:!item.enabled}).then(loadLearning)}>{item.enabled?'Disable':'Enable'}</button><button type="button" onClick={()=>{const value=window.prompt('Edit feedback',item.preferred_behavior);if(value)void updateLearningFeedback(item.id,{preferred_behavior:value}).then(loadLearning)}}>Edit</button><button type="button" onClick={()=>void deleteLearningFeedback(item.id).then(loadLearning)}>Delete</button></p>)}</section>
      <section className="memory-panel"><strong>Reasoning</strong><button type="button" onClick={()=>void loadReasoning()}>Status & history</button><button type="button" onClick={()=>void clearReasoning().then(loadReasoning)}>Clear history</button><input value={reasoningText} onChange={e=>setReasoningText(e.target.value)} placeholder="Ask for a local reasoning suggestion"/><button type="button" onClick={()=>void submitReasoning()}>Reason</button><p>{reasoningInfo}</p>{reasoningResults.map(item=><p key={item.id}><strong>{item.reasoning_type}</strong>: {item.reasoning_summary}<button type="button" onClick={()=>void deleteReasoning(item.id).then(loadReasoning)}>Delete</button></p>)}</section>
      <form className="composer" onSubmit={submit}><input value={input} onChange={event => setInput(event.target.value)} maxLength={8000} placeholder="Message NOVA…" aria-label="Chat input" disabled={isLoading} /><button type="submit" disabled={!input.trim() || isLoading}>Send</button></form>
    </section>
  );
}
