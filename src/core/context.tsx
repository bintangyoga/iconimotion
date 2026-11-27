import * as React from "react";
import type { IconOptions } from "../types";

export interface IconiMotionProviderProps extends IconOptions {
  children?: React.ReactNode;
  /**
   * Add the stylesheet to the page automatically (default true). Set false when
   * you import `iconimotion/styles.css` yourself, e.g. for server rendering
   * or a strict Content Security Policy.
   */
  injectStyles?: boolean;
  /** CSP nonce for the injected `<style>` tag. */
  nonce?: string;
}

type ProviderValue = Omit<IconiMotionProviderProps, "children">;

const IconiMotionContext = /* @__PURE__ */ React.createContext<ProviderValue>({});

/** Drops keys whose value is `undefined`, so they don't override inherited defaults. */
export function defined<T extends object>(obj: T): Partial<T> {
  const out: Partial<T> = {};
  for (const key in obj) {
    if (obj[key] !== undefined) out[key] = obj[key];
  }
  return out;
}

/**
 * Sets defaults for every icon inside it. Nested providers merge, and props
 * on an icon always win.
 *
 * ```tsx
 * <IconiMotionProvider size={20} strokeWidth={1.5} easing="smooth">
 *   <App />
 * </IconiMotionProvider>
 * ```
 */
export function IconiMotionProvider({ children, ...options }: IconiMotionProviderProps) {
  const parent = React.useContext(IconiMotionContext);
  // Serialise so a new object literal on every render doesn't re-render all icons.
  const key = JSON.stringify(options);
  const value = React.useMemo(() => ({ ...parent, ...defined(options) }), [parent, key]);
  return <IconiMotionContext.Provider value={value}>{children}</IconiMotionContext.Provider>;
}

export function useIconDefaults(): ProviderValue {
  return React.useContext(IconiMotionContext);
}
