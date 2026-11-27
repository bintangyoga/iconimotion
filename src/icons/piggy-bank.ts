import { createIcon } from "../core/createIcon";

export const PiggyBankIcon = /* @__PURE__ */ createIcon({
  name: "piggy-bank",
  category: "finance",
  accent: "nudge-down",
  nodes: [
    { d: "M11 7.5a7 5.5 0 1 1 0 11a7 5.5 0 1 1 0 -11", shape: "solid" },
    { d: "M18 11.5h1.5a1 1 0 0 1 1 1v1a1 1 0 0 1-1 1H18", shape: "solid" },
    { d: "M7.5 17.4L7.5 20.5" },
    { d: "M14.5 17.4L14.5 20.5" },
    { d: "M14.75 11h.01", shape: "cut" },
    { d: "M9.5 9.75L12.5 9.75", shape: "cut" },
    { d: "M11 2.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", accent: true, shape: "solid" },
  ],
});
