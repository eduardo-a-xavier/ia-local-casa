import { FormEvent, useState } from "react";
import { sendChatMessage } from "../api/client";

interface ChatEntry {
  role: "user" | "assistant" | "system";
  text: string;
}

export default function Chat() {
  const [message, setMessage] = useState("");
  const [entries, setEntries] = useState<ChatEntry[]>([]);

  async function handleSubmit(event: FormEvent) {
    event.preventDefault();
    if (!message.trim()) return;

    setEntries((prev) => [...prev, { role: "user", text: message }]);
    const sent = message;
    setMessage("");

    try {
      const response = await sendChatMessage(sent);
      setEntries((prev) => [...prev, { role: "assistant", text: response.reply }]);
    } catch (err) {
      const text = err instanceof Error ? err.message : "Erro desconhecido";
      setEntries((prev) => [...prev, { role: "system", text }]);
    }
  }

  return (
    <div>
      <h1>Chat</h1>
      <ul>
        {entries.map((entry, i) => (
          <li key={i}>
            <strong>{entry.role}:</strong> {entry.text}
          </li>
        ))}
      </ul>
      <form onSubmit={handleSubmit}>
        <input value={message} onChange={(e) => setMessage(e.target.value)} />
        <button type="submit">Enviar</button>
      </form>
    </div>
  );
}
