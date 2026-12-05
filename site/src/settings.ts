import * as React from "react";
import { DEFAULT_SETTINGS, EASINGS, type Settings, TRIGGERS, VARIANTS } from "./data";

const KEY = "iconimotion:settings";

const inRange = (v: unknown, min: number, max: number, fallback: number) =>
  typeof v === "number" && Number.isFinite(v) && v >= min && v <= max ? v : fallback;

/** Reads saved settings, keeping only values the controls can produce. */
export function parseSettings(raw: string | null): Settings {
  const d = DEFAULT_SETTINGS;
  let v: Partial<Record<keyof Settings, unknown>> = {};
  try {
    const parsed = raw ? JSON.parse(raw) : null;
    if (parsed && typeof parsed === "object") v = parsed;
  } catch {}
  return {
    variant: VARIANTS.includes(v.variant as Settings["variant"]) ? (v.variant as Settings["variant"]) : d.variant,
    size: inRange(v.size, 12, 96, d.size),
    strokeWidth: inRange(v.strokeWidth, 0.5, 3, d.strokeWidth),
    color: typeof v.color === "string" && /^#[0-9a-f]{6}$/i.test(v.color) ? v.color : null,
    easing: EASINGS.includes(v.easing as Settings["easing"]) ? (v.easing as Settings["easing"]) : d.easing,
    duration: inRange(v.duration, 100, 2000, d.duration),
    trigger: Array.isArray(v.trigger)
      ? TRIGGERS.filter((t) => (v.trigger as unknown[]).includes(t))
      : d.trigger,
  };
}

/**
 * Customize settings, remembered in localStorage so they survive reloads and
 * page changes. The first render always uses the defaults, so prerendered HTML
 * hydrates cleanly; saved values apply right after mount.
 */
export function useSettings() {
  const [s, setS] = React.useState<Settings>(DEFAULT_SETTINGS);
  const loaded = React.useRef(false);

  React.useEffect(() => {
    try {
      setS(parseSettings(localStorage.getItem(KEY)));
    } catch {}
    const onStorage = (e: StorageEvent) => {
      if (e.key === KEY) setS(parseSettings(e.newValue));
    };
    window.addEventListener("storage", onStorage);
    return () => window.removeEventListener("storage", onStorage);
  }, []);

  React.useEffect(() => {
    // Skip the first run: it still holds the defaults, not what was saved.
    if (!loaded.current) {
      loaded.current = true;
      return;
    }
    try {
      if (JSON.stringify(s) === JSON.stringify(DEFAULT_SETTINGS)) localStorage.removeItem(KEY);
      else localStorage.setItem(KEY, JSON.stringify(s));
    } catch {}
  }, [s]);

  const set = React.useCallback(<K extends keyof Settings>(k: K, v: Settings[K]) => setS((p) => ({ ...p, [k]: v })), []);
  return { s, setS, set };
}
