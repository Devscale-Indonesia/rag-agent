import { Markdown, StreamingMarkdown } from "@deltakit/markdown";
import { useEffect, useRef } from "react";
import type { Message } from "../types";
import { ToolCall } from "./tool-call";

export function MessageList({
  messages,
  isLoading,
}: {
  messages: Message[];
  isLoading: boolean;
}) {
  const messagesEndRef = useRef<HTMLDivElement>(null);
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <div className="flex-1 overflow-y-auto p-6">
      <div className="max-w-3xl mx-auto">
        {messages.length === 0 && (
          <p className="text-center text-neutral-500 mt-16">Start a conversation.</p>
        )}
        {messages.map((msg, i) => (
          <div key={i} className="mb-5">
            <div className="text-xs font-semibold text-neutral-500 mb-1">
              {msg.role === "user" ? "You" : "Assistant"}
            </div>
            <div>
              {msg.parts.map((part, pi) => {
                if (part.type === "text") {
                  if (msg.role === "user") {
                    return (
                      <span key={pi} className="whitespace-pre-wrap text-sm">
                        {part.text}
                      </span>
                    );
                  }
                  const isStreaming = isLoading && i === messages.length - 1;
                  return (
                    <div
                      key={pi}
                      className="prose prose-sm prose-invert max-w-none prose-table:border-collapse prose-th:border prose-th:border-neutral-700 prose-th:px-3 prose-th:py-2 prose-th:bg-neutral-800 prose-td:border prose-td:border-neutral-700 prose-td:px-3 prose-td:py-2"
                    >
                      {isStreaming ? (
                        <StreamingMarkdown content={part.text} />
                      ) : (
                        <Markdown content={part.text} />
                      )}
                    </div>
                  );
                }
                if (part.type === "tool_call") {
                  return (
                    <ToolCall
                      key={pi}
                      tool_name={part.tool_name}
                      argument={part.argument}
                      result={part.result}
                    />
                  );
                }
                return null;
              })}
            </div>
          </div>
        ))}
        <div ref={messagesEndRef} />
      </div>
    </div>
  );
}
