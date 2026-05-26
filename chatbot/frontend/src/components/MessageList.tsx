import { useEffect, useRef } from "react";
import type { ChatMessage } from "../lib/api";

interface MessageListProps {
  messages: ChatMessage[];
  isLoading: boolean;
  error: string | null;
}

function formatTimestamp(isoDate: string): string {
  return new Intl.DateTimeFormat(undefined, {
    hour: "numeric",
    minute: "2-digit"
  }).format(new Date(isoDate));
}

export function MessageList({ messages, isLoading, error }: MessageListProps) {
  const endRef = useRef<HTMLLIElement | null>(null);

  useEffect(() => {
    endRef.current?.scrollIntoView({ block: "end", behavior: "smooth" });
  }, [messages, isLoading, error]);

  return (
    <section className="messages-panel" aria-label="Conversation history">
      <div className="messages-panel__header">
        <h3 className="messages-panel__title">Conversation</h3>
        <p className="messages-panel__meta">
          {messages.length} message{messages.length === 1 ? "" : "s"}
        </p>
      </div>

      <ol className="message-list" aria-live="polite" aria-relevant="additions text">
        {messages.length === 0 ? (
          <li className="empty-state">
            <h4>No messages yet</h4>
            <p>Start a conversation below. Your chat history stays on the page until you reset it.</p>
          </li>
        ) : (
          messages.map((message) => (
            <li key={message.id} className={`message message--${message.role}`}>
              <article className="message__bubble">
                <div className="message__meta">
                  <span className="message__role">{message.role}</span>
                  <time dateTime={message.createdAt}>{formatTimestamp(message.createdAt)}</time>
                </div>
                <p className="message__content">{message.content}</p>
              </article>
            </li>
          ))
        )}

        {isLoading ? (
          <li className="message message--assistant message--loading" aria-label="Assistant is typing">
            <article className="message__bubble">
              <div className="message__meta">
                <span className="message__role">assistant</span>
                <span>thinking</span>
              </div>
              <p className="message__content">
                <span className="typing-indicator" aria-hidden="true">
                  <span />
                  <span />
                  <span />
                </span>
                <span className="sr-only">Assistant is generating a response.</span>
              </p>
            </article>
          </li>
        ) : null}

        <li ref={endRef} className="message-list__sentinel" aria-hidden="true" />
      </ol>

      {error ? (
        <aside className="error-banner" role="alert">
          <strong>Something went wrong.</strong>
          <span>{error}</span>
        </aside>
      ) : null}
    </section>
  );
}