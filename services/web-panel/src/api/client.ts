// Cliente HTTP do core-api. O painel web não implementa lógica própria de
// autorização — apenas envia o JWT recebido no login (ver docs/architecture.md).

const API_BASE = "/api";

export interface TokenResponse {
  access_token: string;
  refresh_token: string;
  token_type: string;
}

export interface ChatResponse {
  reply: string;
}

async function postJson<T>(path: string, body: unknown): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  if (!response.ok) {
    // Fase 0: os endpoints ainda respondem 501 (ver docs/roadmap.md).
    throw new Error(`Requisição falhou (${response.status})`);
  }
  return response.json() as Promise<T>;
}

export function login(username: string, password: string): Promise<TokenResponse> {
  return postJson<TokenResponse>("/auth/login", { username, password });
}

export function sendChatMessage(message: string): Promise<ChatResponse> {
  return postJson<ChatResponse>("/chat", { message, source: "web" });
}
