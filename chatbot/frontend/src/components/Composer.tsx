import { useId, useState, type FormEvent, type KeyboardEvent } from "react";

interface ComposerProps {
  onSend: (message: string) => void;
  disabled: boolean;
  placeholder?: string;
}

export function Composer({ onSend, disabled, placeholder = "Ask the assistant anything..." }: ComposerProps) {
  const [draft, setDraft] = useState("");
  const fieldId = useId();

  function submitDraft() {
    const trimmed = draft.trim();
    if (!trimmed || disabled) {
      return;
    }

    onSend(trimmed);
    setDraft("");
  }

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    submitDraft();
  }

  function handleKeyDown(event: KeyboardEvent<HTMLTextAreaElement>) {
    if (event.key === "Enter" && !event.shiftKey) {
      event.preventDefault();
      submitDraft();
    }
  }

  return (
    <form className="composer" onSubmit={handleSubmit}>
      <div className="composer__field">
        <label className="composer__label" htmlFor={fieldId}>
          Message
        </label>
        <textarea
          id={fieldId}
          className="composer__textarea"
          value={draft}
          onChange={(event) => setDraft(event.target.value)}
          onKeyDown={handleKeyDown}
          placeholder={placeholder}
          rows={4}
          disabled={disabled}
          maxLength={4000}
        />
      </div>

      <div className="composer__footer">
        <p className="composer__hint">Press Enter to send. Shift + Enter for a new line.</p>
        <button className="button button--primary" type="submit" disabled={disabled || draft.trim().length === 0}>
          Send
        </button>
      </div>
    </form>
  );
}