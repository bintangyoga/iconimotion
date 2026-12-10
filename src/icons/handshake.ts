import { createIcon } from "../core/createIcon";

export const HandshakeIcon = /* @__PURE__ */ createIcon({
  name: "handshake",
  category: "people",
  accent: "wiggle",
  nodes: [
    { d: "M2.5 8L4 8Q5 8 5 9L5 15Q5 16 4 16L2.5 16" },
    { d: "M21.5 8L20 8Q19 8 19 9L19 15Q19 16 20 16L21.5 16" },
    { d: "M5 9h3.5l2.5-1.5h3l5 1.5" },
    { d: "M19 15h-2l-3.5 3a1.3 1.3 0 0 1-1.8-1.8l-1 1a1.3 1.3 0 0 1-1.8-1.8L7.5 16.5 5 15" },
    { d: "M11 7.5 8.5 11a1.4 1.4 0 0 0 2.2 1.6L12.5 10.5l4.5 4.5", accent: true },
  ],
});
