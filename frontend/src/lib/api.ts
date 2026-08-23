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
