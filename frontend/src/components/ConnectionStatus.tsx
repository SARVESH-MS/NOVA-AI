import type { HealthStatus } from "../lib/api";

const statusText: Record<HealthStatus, string> = {
  checking: "Checking local backend",
  connected: "Local backend connected",
  unavailable: "Local backend unavailable"
};

export function ConnectionStatus({ status }: { status: HealthStatus }) {
  return <div className="status" aria-live="polite"><span className={`status-dot ${status}`} />{statusText[status]}</div>;
}
