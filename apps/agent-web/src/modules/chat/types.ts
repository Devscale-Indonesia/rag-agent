export type Part =
  | { type: "text"; text: string }
  | { type: "tool_call"; tool_name: string; argument: string; callId?: string; result?: string };

export interface Message {
  role: "user" | "assistant";
  parts: Part[];
}
