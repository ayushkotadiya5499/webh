export type ChatRole = "user" | "assistant";

export interface ChatMessage {
  id: string;
  role: ChatRole;
  content: string;
  createdAt: string;
}

export interface ChatRequestMessage {
  role: ChatRole;
  content: string;
}

export interface ChatRequest {
  messages: ChatRequestMessage[];
}

export interface ChatResponse {
  message: ChatMessage;
  raw: unknown;
}

export interface ApiErrorShape {
  message: string;
  status?: number;
}

const DEFAULT_BASE_URL = "http://localhost:4000";
const DEFAULT_CHAT_PATH = "/api/v1/chat";

export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? DEFAULT_BASE_URL;
export const CHAT_ENDPOINT = import.meta.env.VITE_CHAT_ENDPOINT ?? DEFAULT_CHAT_PATH;

function resolveChatUrl(): string {
  return new URL(CHAT_ENDPOINT, API_BASE_URL).toString();
}

async function readResponseBody(response: Response): Promise<unknown> {
  const text = await response.text();

  if (!text) {
    return null;
  }

  try {
    return JSON.parse(text) as unknown;
  } catch {
    return text;
  }
}

function createMessage(role: ChatRole, content: string): ChatMessage {
  return {
    id: crypto.randomUUID(),
    role,
    content,
    createdAt: new Date().toISOString()
  };
}

function extractContent(payload: unknown): string {
  if (typeof payload === "string") {
    return payload;
  }

  if (payload && typeof payload === "object") {
    const record = payload as Record<string, unknown>;
    const message = record.message;

    if (message && typeof message === "object") {
      const messageRecord = message as Record<string, unknown>;
      if (typeof messageRecord.content === "string" && messageRecord.content.trim().length > 0) {
        return messageRecord.content;
      }
    }

    const candidates = [record.reply, record.content, record.response, record.text, record.output];

    for (const candidate of candidates) {
      if (typeof candidate === "string" && candidate.trim().length > 0) {
        return candidate;
      }
    }

    if (Array.isArray(record.messages) && record.messages.length > 0) {
      const lastMessage = record.messages[record.messages.length - 1] as Record<string, unknown> | undefined;
      const lastContent = lastMessage?.content;
      if (typeof lastContent === "string" && lastContent.trim().length > 0) {
        return lastContent;
      }
    }
  }

  return "I received a response, but I could not read it clearly.";
}

function extractErrorMessage(payload: unknown): string {
  if (typeof payload === "string") {
    return payload;
  }

  if (payload && typeof payload === "object") {
    const record = payload as Record<string, unknown>;
    const detail = record.detail;
    if (typeof detail === "string" && detail.trim().length > 0) {
      return detail;
    }
  }

  return "The chatbot service returned an error.";
}

export async function sendChatMessage(request: ChatRequest): Promise<ChatResponse> {
  const response = await fetch(resolveChatUrl(), {
    method: "POST",
    headers: {
      Accept: "application/json",
      "Content-Type": "application/json"
    },
    body: JSON.stringify(request)
  });

  const raw = await readResponseBody(response);

  if (!response.ok) {
    const error: ApiErrorShape = {
      message: extractErrorMessage(raw),
      status: response.status
    };
    throw error;
  }

  const message = createMessage("assistant", extractContent(raw));

  return {
    message,
    raw
  };
}
