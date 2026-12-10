import { createIcon } from "../core/createIcon";

export const CreditScoreIcon = /* @__PURE__ */ createIcon({
  name: "credit-score",
  category: "finance",
  accent: "needle",
  nodes: [
    { d: "M3.5 15.5A8.5 8.5 0 0 1 6.77 8.8" },
    { d: "M8.27 7.86A8.5 8.5 0 0 1 15.73 7.86" },
    { d: "M17.23 8.8A8.5 8.5 0 0 1 20.5 15.5" },
    { d: "M12 15.5L15.5 10.5", accent: true },
    { d: "M12 14a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "solid" },
  ],
});
