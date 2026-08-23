import { useEffect, useState } from "react";
import { ConnectionStatus } from "./components/ConnectionStatus";
import { PlaceholderChat } from "./features/chat/PlaceholderChat";
import { checkBackendHealth, type HealthStatus } from "./lib/api";

export function App() {
  const [status, setStatus] = useState<HealthStatus>("checking");

  useEffect(() => {
    let active = true;
    const refresh = async () => { const healthy = await checkBackendHealth(); if (active) setStatus(healthy ? "connected" : "unavailable"); };
    void refresh();
    const timer = window.setInterval(() => void refresh(), 10_000);
    return () => { active = false; window.clearInterval(timer); };
  }, []);

  return <main className="app-shell min-h-screen"><header><div><p className="eyebrow">LOCAL DESKTOP ASSISTANT</p><h1>NOVA AI</h1></div><ConnectionStatus status={status} /></header><section className="hero"><h2>Foundation online.</h2><p>Private, local-first assistance begins here. Future modules will add capabilities behind explicit safety controls.</p></section><PlaceholderChat /></main>;
}
