import { createIcon } from "../core/createIcon";

export const ReplyAllIcon = /* @__PURE__ */ createIcon({
  name: "reply-all",
  category: "communication",
  accent: "nudge-left",
  nodes: [
    { d: "M7.5 6.5L4.06 9.94Q3 11 4.06 12.06L7.5 15.5" },
    { d: "M12 6.5L8.56 9.94Q7.5 11 8.56 12.06L12 15.5", accent: true },
    { d: "M7.5 11h6a6 6 0 0 1 6 6v1.5", accent: true },
  ],
});
