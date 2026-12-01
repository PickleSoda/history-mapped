import { useSyncExternalStore } from 'react';

/**
 * What the editor has open, for the AI panel to send with each message.
 *
 * The AI sidebar lives in the app layout, outside the page's own state (the
 * map-story editor keeps its selected step in local state). The page writes
 * its focus here; the chat reads it when a message is sent, and the panel
 * shows it so the editor knows what the assistant is told. The server checks
 * it against the bound record and adds one line to the assistant's
 * instructions. It is never part of the session's identity, so moving to
 * another step does not start a new chat.
 */
export type AiFocus = {
    /** Slug of the map story open in the editor. */
    map_story: string;
    /** The selected step's id (stable across edits, unlike its index). */
    step_id: string;
    /** 1-based, for the chip only; the server derives its own. */
    step_number: number;
    step_title: string | null;
    /** The editor holds changes the assistant cannot see yet. */
    dirty: boolean;
};

let current: AiFocus | null = null;
const listeners = new Set<() => void>();

const same = (a: AiFocus | null, b: AiFocus | null) =>
    JSON.stringify(a) === JSON.stringify(b);

export function setAiFocus(next: AiFocus | null): void {
    if (same(current, next)) {
        return;
    }

    current = next;
    listeners.forEach((listener) => listener());
}

export function getAiFocus(): AiFocus | null {
    return current;
}

function subscribe(listener: () => void): () => void {
    listeners.add(listener);

    return () => listeners.delete(listener);
}

/** The current focus, re-rendering when it changes. */
export function useAiFocus(): AiFocus | null {
    return useSyncExternalStore(subscribe, getAiFocus, () => null);
}
