import { createIcon } from "../core/createIcon";

export const PacifierIcon = /* @__PURE__ */ createIcon({
  name: "pacifier",
  category: "baby",
  accent: "swing",
  nodes: [
    { d: "M9.75 8.5V6.25a2.25 2.25 0 0 1 4.5 0V8.5" },
    { d: "M3.5 11.25c0-1.9 1.5-2.75 3.5-2.75h10c2 0 3.5.85 3.5 2.75S19 14 17 14H7c-2 0-3.5-.85-3.5-2.75Z", shape: "solid" },
    { d: "M12 11.25h.01", shape: "cut" },
    { d: "M12 14.75a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", accent: true },
  ],
});
