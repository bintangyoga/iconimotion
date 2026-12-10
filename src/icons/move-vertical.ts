import { createIcon } from "../core/createIcon";

export const MoveVerticalIcon = /* @__PURE__ */ createIcon({
  name: "move-vertical",
  category: "navigation",
  accent: "pulse",
  nodes: [
    { d: "M12 3.5L12 20.5" },
    { d: "M8.5 7L10.94 4.56Q12 3.5 13.06 4.56L15.5 7", accent: true },
    { d: "M8.5 17L10.94 19.44Q12 20.5 13.06 19.44L15.5 17", accent: true },
  ],
});
