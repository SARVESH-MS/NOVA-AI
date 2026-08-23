import { FormEvent, useState } from "react";
import { sendChatMessage } from "../../lib/api";

type Message = { role: "user" | "nova"; content: string };

export function PlaceholderChat() {
  const [messages, setMessages] = useState<Message[]>([{ role: "nova", content: "Hello. I am NOVA, your local text assistant." }]);
  const [input, setInput] = useState("");
  const [conversationId, setConversationId] = useState<string>();
  const [error, setError] = useState<string>();
  const [isLoading, setIsLoading] = useState(false);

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

  return (
    <section className="chat-card" aria-label="NOVA local chat">
      {messages.map((message, index) => <div className={`message ${message.role}`} key={`${message.role}-${index}`}><strong>{message.role === "nova" ? "NOVA" : "You"}</strong><p>{message.content}</p></div>)}
      {isLoading && <div className="message nova"><strong>NOVA</strong><p>Thinking locally…</p></div>}
      {error && <p className="chat-error" role="alert">{error}</p>}
      <form className="composer" onSubmit={submit}><input value={input} onChange={event => setInput(event.target.value)} maxLength={8000} placeholder="Message NOVA…" aria-label="Chat input" disabled={isLoading} /><button type="submit" disabled={!input.trim() || isLoading}>Send</button></form>
    </section>
  );
}
