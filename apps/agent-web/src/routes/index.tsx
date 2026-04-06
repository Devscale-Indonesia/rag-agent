import { createFileRoute } from "@tanstack/react-router";
import { ChatInput } from "../modules/chat/components/chat-input";
import { MessageList } from "../modules/chat/components/message-list";
import { useChat } from "../modules/chat/hooks/use-chat";
import { Sidebar } from "../modules/session/components/sidebar";
import { useSessions } from "../modules/session/hooks/use-sessions";

export const Route = createFileRoute("/")({
  component: Chat,
});

function Chat() {
  const { sessions, activeSession, setActiveSession, newSession, deleteSession } = useSessions();
  const { messages, isLoading, sendMessage, stop } = useChat(activeSession);

  return (
    <div className="flex h-screen font-sans text-neutral-200 bg-neutral-950">
      <Sidebar
        sessions={sessions}
        activeSession={activeSession}
        onSelect={setActiveSession}
        onNew={newSession}
        onDelete={deleteSession}
      />
      <div className="flex-1 flex flex-col min-w-0">
        <MessageList messages={messages} isLoading={isLoading} />
        <ChatInput isLoading={isLoading} onSend={sendMessage} onStop={stop} />
      </div>
    </div>
  );
}
