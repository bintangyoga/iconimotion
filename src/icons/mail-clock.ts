import { createIcon } from "../core/createIcon";

export const MailClockIcon = /* @__PURE__ */ createIcon({
  name: "mail-clock",
  category: "communication",
  accent: "hand",
  pivot: [17.5, 17.5],
  nodes: [
    { d: "M11 19L6.5 19Q3.5 19 3.5 16L3.5 8Q3.5 5 6.5 5L17.5 5Q20.5 5 20.5 8L20.5 11", shape: "solid" },
    { d: "M4.5 7.5L11.03 12.29Q12 13 12.97 12.29L18.5 8.2", shape: "cut" },
    { d: "M17.5 13.5a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", shape: "solid" },
    { d: "M17.5 15.5L17.5 16.9Q17.5 17.5 17.97 17.87L18.9 18.6", accent: true, shape: "cut" },
  ],
});
