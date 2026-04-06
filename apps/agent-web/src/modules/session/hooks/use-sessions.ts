import { useEffect, useState } from "react";
import { STORAGE_KEY } from "../types";

function loadSessions(): string[] {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return JSON.parse(raw);
  } catch {
    /* ignore */
  }
  return [];
}

function saveSessions(sessions: string[]) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(sessions));
}

export function useSessions() {
  const [sessions, setSessions] = useState<string[]>(loadSessions);
  const [activeSession, setActiveSession] = useState<string>(
    () => sessions[0] || crypto.randomUUID(),
  );

  useEffect(() => {
    setSessions((prev) => {
      if (prev.includes(activeSession)) return prev;
      const next = [activeSession, ...prev];
      saveSessions(next);
      return next;
    });
  }, [activeSession]);

  const newSession = () => {
    setActiveSession(crypto.randomUUID());
  };

  const deleteSession = (id: string) => {
    setSessions((prev) => {
      const next = prev.filter((s) => s !== id);
      saveSessions(next);
      if (id === activeSession) {
        setActiveSession(next[0] || crypto.randomUUID());
      }
      return next;
    });
  };

  return { sessions, activeSession, setActiveSession, newSession, deleteSession };
}
