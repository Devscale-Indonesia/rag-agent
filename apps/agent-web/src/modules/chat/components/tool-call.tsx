import { useState } from "react";

export function ToolCall({
  tool_name,
  argument,
  result,
}: {
  tool_name: string;
  argument: string;
  result?: string;
}) {
  const [open, setOpen] = useState(false);

  return (
    <div className="my-2 rounded-md border border-neutral-700 bg-neutral-800/50 text-sm">
      <button
        type="button"
        onClick={() => setOpen(!open)}
        className="w-full flex items-center gap-2 px-3 py-2 text-left text-neutral-400 hover:text-neutral-200 cursor-pointer"
      >
        <span className={`transition-transform text-xs ${open ? "rotate-90" : ""}`}>&#9654;</span>
        <span className="font-mono text-xs">{tool_name}</span>
        {result ? (
          <span className="ml-auto text-xs text-green-500">done</span>
        ) : (
          <span className="ml-auto text-xs text-yellow-500 animate-pulse">running...</span>
        )}
      </button>
      {open && (
        <div className="border-t border-neutral-700 px-3 py-2 space-y-2">
          <div>
            <div className="text-xs text-neutral-500 mb-1">Arguments</div>
            <pre className="text-xs text-neutral-300 whitespace-pre-wrap break-all">{argument}</pre>
          </div>
          {result && (
            <div>
              <div className="text-xs text-neutral-500 mb-1">Result</div>
              <pre className="text-xs text-neutral-300 whitespace-pre-wrap break-all max-h-40 overflow-y-auto">
                {result}
              </pre>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
