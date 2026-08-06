import { FormEvent, useState } from "react";
import { login } from "../api/client";

export default function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [status, setStatus] = useState<string | null>(null);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    setStatus(null);
    try {
      await login(username, password);
      setStatus("Login OK.");
    } catch (err) {
      setStatus(err instanceof Error ? err.message : "Erro desconhecido");
    }
  }

  return (
    <div>
      <h1>ia-local-casa</h1>
      <form onSubmit={handleSubmit}>
        <div>
          <label>
            Usuário
            <input value={username} onChange={(e) => setUsername(e.target.value)} />
          </label>
        </div>
        <div>
          <label>
            Senha
            <input
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
          </label>
        </div>
        <button type="submit">Entrar</button>
      </form>
      {status && <p>{status}</p>}
    </div>
  );
}
