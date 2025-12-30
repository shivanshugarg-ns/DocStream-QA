import { useEffect, useMemo, useRef, useState } from "react";
import { askQuestion, resetConversation } from "../api/client";
import { ChatAnswer, SourceCitation } from "../api/types";
import SourceCitations from "./SourceCitations";

interface Message {
  role: "user" | "assistant";
  content: string;
  citations?: SourceCitation[];
}

function getSessionId() {
  const key = "docqa-session-id";
  const existing = localStorage.getItem(key);
  if (existing) return existing;
  const id = crypto.randomUUID();
  localStorage.setItem(key, id);
  return id;
}

export default function ChatPanel() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const sessionId = useMemo(() => getSessionId(), []);
  const bottomRef = useRef<HTMLDivElement | null>(null);

  const scrollToBottom = () => {
    requestAnimationFrame(() => {
      bottomRef.current?.scrollIntoView({ behavior: "smooth" });
    });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleKeyDown = (e: React.KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      if (!isLoading) {
        void handleAsk();
      }
    }
  };

  const handleAsk = async () => {
    if (!question.trim()) {
      setError("Enter a question");
      return;
    }
    setIsLoading(true);
    setError(null);
    const currentQuestion = question;
    setMessages((prev) => [...prev, { role: "user", content: currentQuestion }]);
    setQuestion("");

    try {
      const res: ChatAnswer = await askQuestion({
        session_id: sessionId,
        question: currentQuestion,
      });
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: res.answer, citations: res.citations },
      ]);
    } catch (err: any) {
      setError(err.message || "Chat request failed");
    } finally {
      setIsLoading(false);
    }
  };

  const handleReset = async () => {
    await resetConversation(sessionId);
    setMessages([]);
    setError(null);
  };

  return (
    <div className="chat-panel card">
      <div className="card-header chat-header">
        <div>
          <h2>Chat</h2>
          <p className="muted">Ask questions about your uploaded documents.</p>
        </div>
        <div className="actions">
          <button className="btn" onClick={handleReset} disabled={isLoading}>Reset conversation</button>
        </div>
      </div>
      <div className="card-body chat-body">
        <div className="messages">
          {messages.length === 0 && <div className="muted">No messages yet.</div>}
          {messages.map((m, idx) => (
            <div key={idx} className={`msg ${m.role}`}>
              <div className="msg-role">{m.role === "user" ? "You" : "AI"}</div>
              <div className="msg-content">{m.content}</div>
              {m.citations && m.citations.length > 0 && (
                <SourceCitations citations={m.citations} />
              )}
            </div>
          ))}
          <div ref={bottomRef} />
        </div>
        {error && <div className="alert error">{error}</div>}
      </div>
      <div className="card-footer chat-input">
        <textarea
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={handleKeyDown}
          placeholder="Ask a question about your documents"
          rows={3}
        />
        <div className="input-actions">
          <button className="btn" onClick={handleReset} disabled={isLoading}>Reset</button>
          <button className="btn primary" onClick={handleAsk} disabled={isLoading}>
            {isLoading ? "Thinking..." : "Send"}
          </button>
        </div>
      </div>
    </div>
  );
}
