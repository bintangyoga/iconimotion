import { createIcon } from "../core/createIcon";

export const OutboxIcon = /* @__PURE__ */ createIcon({
  name: "outbox",
  category: "communication",
  accent: "nudge-up",
  nodes: [
    { d: "M3.5 13.5V17a2.5 2.5 0 0 0 2.5 2.5h12a2.5 2.5 0 0 0 2.5-2.5v-3.5", shape: "solid" },
    { d: "M3.5 13.5L7 13.5Q8 13.5 8.51 14.36L8.99 15.14Q9.5 16 10.5 16L13.5 16Q14.5 16 15.01 15.14L15.49 14.36Q16 13.5 17 13.5L20.5 13.5", shape: "cut" },
    { d: "M12 12L12 3.5", accent: true },
    { d: "M8.5 7L10.94 4.56Q12 3.5 13.06 4.56L15.5 7", accent: true },
  ],
});
