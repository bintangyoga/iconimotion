import { createIcon } from "../core/createIcon";

export const GenderRevealIcon = /* @__PURE__ */ createIcon({
  name: "gender-reveal",
  category: "pregnancy",
  accent: "pop",
  nodes: [
    { d: "M12 3.5c3.6 0 6 2.9 6 6.3 0 3.9-3 7.2-6 7.2s-6-3.3-6-7.2c0-3.4 2.4-6.3 6-6.3Z", shape: "solid" },
    { d: "M12 17c-1.2 1.5 1.2 2.5 0 4" },
    { d: "M10 8.5a2 2 0 1 1 2.6 1.9c-.4.15-.6.5-.6.9v.6", accent: true, shape: "cut" },
    { d: "M12 14h.01", accent: true, shape: "cut" },
    { d: "M3.75 6h.01", accent: true },
    { d: "M20.25 6h.01", accent: true },
    { d: "M4 12.5h.01", accent: true },
    { d: "M20 12.5h.01", accent: true },
  ],
});
