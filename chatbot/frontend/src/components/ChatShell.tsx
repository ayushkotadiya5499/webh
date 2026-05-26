import type { ReactNode } from "react";

interface ChatShellProps {
  title: string;
  subtitle: string;
  status: string;
  children: ReactNode;
  onReset: () => void;
  canReset: boolean;
  theme: "light" | "dark-night";
  onToggleTheme: () => void;
}

export function ChatShell({
  title,
  subtitle,
  status,
  children,
  onReset,
  canReset,
  theme,
  onToggleTheme
}: ChatShellProps) {
  return (
    <div className="app-shell">
      <header className="top-bar">
        <div className="top-bar__brand" aria-label="Chatbot application title">
          <span className="top-bar__badge" aria-hidden="true">
            CB
          </span>
          <div>
            <p className="top-bar__eyebrow">Production chatbot</p>
            <h1 className="top-bar__title">{title}</h1>
          </div>
        </div>

        <div className="top-bar__actions">
          <p className="top-bar__status" aria-live="polite">
            {status}
          </p>
          <button
            className="button button--ghost"
            type="button"
            onClick={onToggleTheme}
            aria-label={`Switch to ${theme === "light" ? "Dark Night" : "Light"} theme`}
          >
            {theme === "light" ? "🌙 Dark Night" : "☀️ Light Mode"}
          </button>
          <button className="button button--ghost" type="button" onClick={onReset} disabled={!canReset}>
            Reset chat
          </button>
        </div>
      </header>

      <main className="chat-card" aria-label="Chat workspace">
        <section className="chat-card__intro" aria-label="Chat description">
          <p className="chat-card__kicker">Brutalist interface</p>
          <h2 className="chat-card__headline">{subtitle}</h2>
        </section>

        {children}
      </main>
    </div>
  );
}