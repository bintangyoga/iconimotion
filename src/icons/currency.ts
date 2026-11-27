import { createIcon } from "../core/createIcon";

export const CurrencyIcon = /* @__PURE__ */ createIcon({
  name: "currency",
  category: "finance",
  accent: "turn",
  nodes: [
    { d: "M12 6.75a5.25 5.25 0 1 1 0 10.5a5.25 5.25 0 1 1 0 -10.5", shape: "solid" },
    { d: "M5 5L8.3 8.3" },
    { d: "M19 5L15.7 8.3" },
    { d: "M5 19L8.3 15.7" },
    { d: "M19 19L15.7 15.7" },
  ],
});
