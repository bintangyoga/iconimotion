import { createIcon } from "../core/createIcon";

export const FaucetIcon = /* @__PURE__ */ createIcon({
  name: "faucet",
  category: "household",
  accent: "nudge-down",
  nodes: [
    { d: "M3.5 8H4.5a1 1 0 0 1 1 1V12a1 1 0 0 1 -1 1H3.5a1 1 0 0 1 -1 -1V9a1 1 0 0 1 1 -1Z", shape: "solid" },
    { d: "M5.5 10.5H11a4 4 0 0 1 4 4v.5" },
    { d: "M9 10.5L9 6" },
    { d: "M6.5 6L11.5 6" },
    { d: "M15 17c.9 1.2 1.5 2 1.5 2.7a1.5 1.5 0 0 1-3 0c0-.7.6-1.5 1.5-2.7Z", accent: true, shape: "solid" },
  ],
});
