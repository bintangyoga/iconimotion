import { createIcon } from "../core/createIcon";

export const HistoryIcon = /* @__PURE__ */ createIcon({
  name: "history",
  category: "finance",
  accent: "spin",
  nodes: [
    { d: "M3.5 12A8.5 8.5 0 1 0 6 6" },
    { d: "M6 2.5L6 4.5Q6 6 7.5 6L9.5 6" },
    { d: "M12 7.5L12 11Q12 12 12.83 12.55L15 14", accent: true },
  ],
});
