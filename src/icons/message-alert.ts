import { createIcon } from "../core/createIcon";

export const MessageAlertIcon = /* @__PURE__ */ createIcon({
  name: "message-alert",
  category: "communication",
  accent: "pulse",
  nodes: [
    { d: "M6.5 4.5h11a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H9.5l-4.2 3.2a.5.5 0 0 1-.8-.4V7.5a3 3 0 0 1 2-3Z", shape: "solid" },
    { d: "M12.5 7.75L12.5 11", accent: true, shape: "cut" },
    { d: "M12.5 14h.01", accent: true, shape: "cut" },
  ],
});
