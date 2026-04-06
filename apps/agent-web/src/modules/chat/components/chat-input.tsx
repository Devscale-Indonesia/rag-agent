export function ChatInput({
  isLoading,
  onSend,
  onStop,
}: {
  isLoading: boolean;
  onSend: (text: string) => void;
  onStop: () => void;
}) {
  return (
    <div className="border-t border-neutral-800 p-4 bg-neutral-900">
      <form
        className="max-w-3xl mx-auto flex gap-2"
        onSubmit={(e) => {
          e.preventDefault();
          const input = e.currentTarget.elements.namedItem("message") as HTMLInputElement;
          if (!input.value.trim() || isLoading) return;
          onSend(input.value);
          input.value = "";
        }}
      >
        <input
          name="message"
          placeholder="Type a message..."
          autoComplete="off"
          className="flex-1 py-2.5 px-3.5 bg-neutral-800 border border-neutral-700 rounded-md text-neutral-100 text-sm outline-none placeholder:text-neutral-500 focus:border-neutral-500"
        />
        {isLoading ? (
          <button
            type="button"
            onClick={onStop}
            className="px-5 py-2.5 bg-red-600 text-white rounded-md font-semibold text-sm cursor-pointer hover:bg-red-700"
          >
            Stop
          </button>
        ) : (
          <button
            type="submit"
            className="px-5 py-2.5 bg-white text-neutral-900 rounded-md font-semibold text-sm cursor-pointer hover:bg-neutral-200"
          >
            Send
          </button>
        )}
      </form>
    </div>
  );
}
