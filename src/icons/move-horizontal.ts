import { createIcon } from "../core/createIcon";

export const MoveHorizontalIcon = /* @__PURE__ */ createIcon({
  name: "move-horizontal",
  category: "navigation",
  accent: "pulse",
  nodes: [
    { d: "M3.5 12L20.5 12" },
    { d: "M7 8.5L4.56 10.94Q3.5 12 4.56 13.06L7 15.5", accent: true },
    { d: "M17 8.5L19.44 10.94Q20.5 12 19.44 13.06L17 15.5", accent: true },
  ],
});
