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

export async function sendChatMessage(message: string, conversationId?: string): Promise<ChatReply> {
  const response = await fetch(`${apiUrl}/chat`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message, conversation_id: conversationId }) });
  if (!response.ok) {
    const payload = await response.json().catch(() => ({ detail: "Local chat request failed." }));
    throw new Error(typeof payload.detail === "string" ? payload.detail : "Local chat request failed.");
  }
  return response.json() as Promise<ChatReply>;
}
