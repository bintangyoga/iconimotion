import { createIcon } from "../core/createIcon";

export const MessageReplyIcon = /* @__PURE__ */ createIcon({
  name: "message-reply",
  category: "communication",
  accent: "nudge-left",
  nodes: [
    { d: "M6.5 4.5h11a3 3 0 0 1 3 3v7a3 3 0 0 1-3 3H9.5l-4.2 3.2a.5.5 0 0 1-.8-.4V7.5a3 3 0 0 1 2-3Z", shape: "solid" },
    { d: "M10.5 7.5L9.06 8.94Q8 10 9.06 11.06L10.5 12.5", accent: true, shape: "cut" },
    { d: "M8 10h4.5a3 3 0 0 1 3 3v.5", accent: true, shape: "cut" },
  ],
});
