import { useState } from "react";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export default function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [chatId, setChatId] = useState(() => crypto.randomUUID());

  async function send(e) {
    e.preventDefault();
    const q = question.trim();
    if (!q || loading) return;
    setMessages((m) => [...m, { role: "You", text: q }]);
    setQuestion("");
    setLoading(true);
    try {
      const res = await fetch(`${API}/api/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: q, conversation_id: chatId }),
      });
      if (!res.ok) throw new Error();
      const data = await res.json();
      setMessages((m) => [...m, { role: "FinBase", text: data.answer, sources: data.sources }]);
    } catch {
      setMessages((m) => [...m, { role: "FinBase", text: "Something went wrong. Please try again." }]);
    }
    setLoading(false);
  }

  return (
    <main style={{ maxWidth: 700, margin: "0 auto", padding: 16, width: "100%" }}>
      <h2>FinBase Support</h2>
      {messages.map((m, i) => (
        <div key={i} style={{ border: "1px solid #ccc", borderRadius: 8, padding: 12, marginBottom: 8, textAlign: "left" }}>
          <b>{m.role}:</b> {m.text}
          {m.sources?.map((s) => (
            <div key={s.id} style={{ fontSize: 13, opacity: 0.7 }}>
              [{s.id}] {s.document}, page {s.page}
            </div>
          ))}
        </div>
      ))}
      {loading && <p>Thinking...</p>}
      <form onSubmit={send} style={{ display: "flex", gap: 8 }}>
        <input value={question} onChange={(e) => setQuestion(e.target.value)}
          placeholder="Ask your question..." style={{ flex: 1, padding: 10 }} />
        <button disabled={loading}>Send</button>
        <button type="button" disabled={loading}
          onClick={() => { setMessages([]); setChatId(crypto.randomUUID()); }}>Reset</button>
      </form>
    </main>
  );
}