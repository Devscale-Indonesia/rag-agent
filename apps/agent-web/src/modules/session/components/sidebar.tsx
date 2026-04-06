export function Sidebar({
  sessions,
  activeSession,
  onSelect,
  onNew,
  onDelete,
}: {
  sessions: string[];
  activeSession: string;
  onSelect: (id: string) => void;
  onNew: () => void;
  onDelete: (id: string) => void;
}) {
  return (
    <div className="w-64 border-r border-neutral-800 flex flex-col bg-neutral-900">
      <div className="p-3 border-b border-neutral-800">
        <button
          type="button"
          onClick={onNew}
          className="w-full py-2 px-3 bg-white text-neutral-900 rounded-md font-semibold text-sm cursor-pointer hover:bg-neutral-200"
        >
          + New Chat
        </button>
      </div>
      <div className="flex-1 overflow-y-auto p-2">
        {sessions.map((id) => (
          <div
            key={id}
            className={`flex items-center gap-1 px-2.5 py-2 mb-1 rounded-md cursor-pointer text-sm ${id === activeSession ? "bg-neutral-800" : "hover:bg-neutral-800/50"}`}
          >
            <div onClick={() => onSelect(id)} className="flex-1 truncate">
              {id.slice(0, 8)}
            </div>
            <button
              type="button"
              onClick={(e) => {
                e.stopPropagation();
                onDelete(id);
              }}
              className="text-neutral-500 hover:text-neutral-300 cursor-pointer text-sm px-1"
            >
              ×
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}
