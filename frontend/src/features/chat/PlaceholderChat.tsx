export function PlaceholderChat() {
  return (
    <section className="chat-card" aria-label="NOVA chat placeholder">
      <div className="message nova"><strong>NOVA</strong><p>Your local assistant foundation is ready.</p></div>
      <div className="message user"><strong>You</strong><p>Voice, AI, and computer-control features will be added in later phases.</p></div>
      <div className="composer"><input disabled value="Chat will be enabled in a future phase." aria-label="Chat input" /><button disabled>Send</button></div>
    </section>
  );
}
