import { createIcon } from "../core/createIcon";

export const MessageTypingIcon = /* @__PURE__ */ createIcon({
  name: "message-typing",
  category: "communication",
  accent: "bounce",
  nodes: [
    { d: "M12 4c4.7 0 8.5 3.4 8.5 7.6s-3.8 7.6-8.5 7.6c-1.2 0-2.3-.2-3.3-.6l-3.8 1.2a.6.6 0 0 1-.8-.8l1.1-3.3C4.2 14.4 3.5 13 3.5 11.6 3.5 7.4 7.3 4 12 4Z", shape: "solid" },
    { d: "M8.5 11.6h.01", accent: true, shape: "cut" },
    { d: "M12 11.6h.01", accent: true, shape: "cut" },
    { d: "M15.5 11.6h.01", accent: true, shape: "cut" },
  ],
});
