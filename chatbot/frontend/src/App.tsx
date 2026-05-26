import { useEffect, useMemo, useState } from "react";
import { ChatShell } from "./components/ChatShell";
import { Composer } from "./components/Composer";
import { MessageList } from "./components/MessageList";
import type { ChatMessage } from "./lib/api";
import { sendChatMessage } from "./lib/api";

const STORAGE_KEY = "chatbot.frontend.history.v1";

function createId(): string {
  return crypto.randomUUID();
}

function createAssistantMessage(content: string): ChatMessage {
  return {
    id: createId(),
    role: "assistant",
    content,
    createdAt: new Date().toISOString()
  };
}

function createUserMessage(content: string): ChatMessage {
  return {
    id: createId(),
    role: "user",
    content,
    createdAt: new Date().toISOString()
  };
}

function loadStoredHistory(): ChatMessage[] {
  if (typeof window === "undefined") {
    return [];
  }

  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) {
      return [
        createAssistantMessage(
          "Welcome. I’m your brutalist chatbot shell — ready for questions, debugging, and conversation."
        )
      ];
    }

    const parsed = JSON.parse(raw) as ChatMessage[];
    if (!Array.isArray(parsed)) {
      return [];
    }

    return parsed.filter(
      (message): message is ChatMessage =>
        typeof message?.id === "string" &&
        (message.role === "user" || message.role === "assistant") &&
        typeof message.content === "string" &&
        typeof message.createdAt === "string"
    );
  } catch {
    return [
      createAssistantMessage("Welcome. I’m ready whenever you are.")
    ];
  }
}

export default function App() {
  const [theme, setTheme] = useState<"light" | "dark-night">(() => {
    if (typeof window !== "undefined") {
      const stored = window.localStorage.getItem("chatbot.frontend.theme");
      if (stored === "dark-night" || stored === "light") {
        return stored as "light" | "dark-night";
      }
      if (window.matchMedia("(prefers-color-scheme: dark)").matches) {
        return "dark-night";
      }
    }
    return "light";
  });

  const [messages, setMessages] = useState<ChatMessage[]>(() => loadStoredHistory());
  const [isSending, setIsSending] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (typeof window === "undefined") {
      return;
    }
    try {
      window.localStorage.setItem("chatbot.frontend.theme", theme);
      if (theme === "dark-night") {
        document.documentElement.setAttribute("data-theme", "dark-night");
      } else {
        document.documentElement.removeAttribute("data-theme");
      }
    } catch {
      // Ignore storage errors.
    }
  }, [theme]);

  useEffect(() => {
    if (typeof window === "undefined") {
      return;
    }

    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(messages));
    } catch {
      // Ignore storage failures so chat remains usable in constrained browsers.
    }
  }, [messages]);

  const status = useMemo(() => {
    if (isSending) {
      return "Assistant is thinking";
    }

    if (error) {
      return "Connection problem";
    }

    return "Ready";
  }, [error, isSending]);

  async function handleSend(message: string) {
    const userMessage = createUserMessage(message);
    const nextMessages = [...messages, userMessage];

    setMessages(nextMessages);
    setIsSending(true);
    setError(null);

    try {
      const response = await sendChatMessage({
        messages: nextMessages.map((item) => ({
          role: item.role,
          content: item.content
        }))
      });

      setMessages((current) => [...current, response.message]);
    } catch (caughtError) {
      const fallback = caughtError as { message?: string };
      setError(fallback.message ?? "We could not reach the chatbot service.");
      setMessages((current) => [
        ...current,
        createAssistantMessage("I could not reach the backend. Please try again in a moment.")
      ]);
    } finally {
      setIsSending(false);
    }
  }

  function handleReset() {
    const greeting = createAssistantMessage(
      "Welcome. I’m your brutalist chatbot shell — ready for questions, debugging, and conversation."
    );
    setMessages([greeting]);
    setError(null);
    setIsSending(false);
  }

  return (
    <ChatShell
      title="Chatbot"
      subtitle="A solid, accessible chat surface for fast back-and-forth conversations."
      status={status}
      onReset={handleReset}
      canReset={!isSending && (messages.length > 1 || error !== null)}
      theme={theme}
      onToggleTheme={() => setTheme((t) => (t === "light" ? "dark-night" : "light"))}
    >
      <div className="chat-grid">
        <MessageList messages={messages} isLoading={isSending} error={error} />
        <Composer onSend={handleSend} disabled={isSending} />
      </div>
    </ChatShell>
  );
}