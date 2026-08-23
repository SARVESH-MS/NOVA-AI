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

async function requestJson<T>(path: string, body: object): Promise<T> {
  const response = await fetch(`${apiUrl}${path}`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!response.ok) {
    const payload = await response.json().catch(() => ({ detail: "Local request failed." }));
    throw new Error(typeof payload.detail === "string" ? payload.detail : "Local request failed.");
  }
  return response.json() as Promise<T>;
}
