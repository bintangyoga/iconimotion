import { createIcon } from "../core/createIcon";

export const CoinIcon = /* @__PURE__ */ createIcon({
  name: "coin",
  category: "finance",
  accent: "flip-x",
  nodes: [
    { d: "M12 3.5a8.5 8.5 0 1 1 0 17a8.5 8.5 0 1 1 0 -17", shape: "solid" },
    { d: "M12 7a5 5 0 1 1 0 10a5 5 0 1 1 0 -10", shape: "cut" },
  ],
});
