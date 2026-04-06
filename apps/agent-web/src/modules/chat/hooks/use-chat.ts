import { fromOpenAiAgents } from "@deltakit/react";
import { useCallback, useEffect, useRef, useState } from "react";
import type { Message, Part } from "../types";

const API_URL = "http://localhost:8001/api/chat/";

export function useChat(sessionId: string) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const abortRef = useRef<AbortController | null>(null);

  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const res = await fetch(`${API_URL}?session_id=${sessionId}`);
        if (!res.ok || cancelled) return;
        const openAiItems = await res.json();
        const deltaMessages = fromOpenAiAgents(openAiItems);
        const msgs: Message[] = deltaMessages.map((m) => ({
          role: m.role as "user" | "assistant",
          parts: m.parts
            .map((p): Part => {
              if (p.type === "text") return { type: "text", text: p.text };
              if (p.type === "tool_call") {
                return {
                  type: "tool_call",
                  tool_name: p.tool_name,
                  argument: p.argument,
                  callId: p.callId,
                  result: p.result,
                };
              }
              return { type: "text", text: "" };
            })
            .filter((p) => !(p.type === "text" && !p.text)),
        }));
        if (!cancelled) setMessages(msgs);
      } catch {
        /* ignore */
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [sessionId]);

  const sendMessage = useCallback(
    async (text: string) => {
      setMessages((prev) => [
        ...prev,
        { role: "user", parts: [{ type: "text", text }] },
        { role: "assistant", parts: [] },
      ]);
      setIsLoading(true);

      const abort = new AbortController();
      abortRef.current = abort;

      try {
        const res = await fetch(API_URL, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ message: text, session_id: sessionId }),
          signal: abort.signal,
        });

        if (!res.ok || !res.body) return;

        const reader = res.body.getReader();
        const decoder = new TextDecoder();
        let buffer = "";

        while (true) {
          const { done, value } = await reader.read();
          if (done) break;
          buffer += decoder.decode(value, { stream: true });

          const lines = buffer.split("\n");
          buffer = lines.pop() || "";

          for (const line of lines) {
            if (!line.startsWith("data: ")) continue;
            try {
              const event = JSON.parse(line.slice(6));

              if (event.type === "text_delta" && event.delta) {
                setMessages((prev) => {
                  const last = prev[prev.length - 1];
                  if (!last || last.role !== "assistant") return prev;
                  const parts = [...last.parts];
                  const lastPart = parts[parts.length - 1];
                  if (lastPart?.type === "text") {
                    parts[parts.length - 1] = { ...lastPart, text: lastPart.text + event.delta };
                  } else {
                    parts.push({ type: "text", text: event.delta });
                  }
                  return [...prev.slice(0, -1), { ...last, parts }];
                });
              } else if (event.type === "tool_call") {
                setMessages((prev) => {
                  const last = prev[prev.length - 1];
                  if (!last || last.role !== "assistant") return prev;
                  const parts = [...last.parts];
                  parts.push({
                    type: "tool_call",
                    tool_name: event.tool_name,
                    argument: event.argument,
                    callId: event.call_id,
                  });
                  return [...prev.slice(0, -1), { ...last, parts }];
                });
              } else if (event.type === "tool_result") {
                setMessages((prev) => {
                  const last = prev[prev.length - 1];
                  if (!last || last.role !== "assistant") return prev;
                  const parts = [...last.parts];
                  for (let i = parts.length - 1; i >= 0; i--) {
                    const p = parts[i];
                    if (
                      p.type === "tool_call" &&
                      (p.callId === event.call_id || !event.call_id) &&
                      !p.result
                    ) {
                      parts[i] = { ...p, result: event.output };
                      break;
                    }
                  }
                  return [...prev.slice(0, -1), { ...last, parts }];
                });
              }
            } catch {
              /* skip malformed */
            }
          }
        }
      } catch (e) {
        if ((e as Error).name !== "AbortError") console.error(e);
      } finally {
        setIsLoading(false);
        abortRef.current = null;
      }
    },
    [sessionId],
  );

  const stop = useCallback(() => {
    abortRef.current?.abort();
  }, []);

  return { messages, isLoading, sendMessage, stop };
}
