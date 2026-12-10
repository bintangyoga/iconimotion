import { createIcon } from "../core/createIcon";

export const AtmIcon = /* @__PURE__ */ createIcon({
  name: "atm",
  category: "finance",
  accent: "nudge-down",
  nodes: [
    { d: "M5.5 3.5H18.5a2.5 2.5 0 0 1 2.5 2.5V9a2.5 2.5 0 0 1 -2.5 2.5H5.5a2.5 2.5 0 0 1 -2.5 -2.5V6a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M7.5 7.5L16.5 7.5", shape: "cut" },
    { d: "M7 11.5L7 19Q7 20.5 8.5 20.5L15.5 20.5Q17 20.5 17 19L17 11.5", accent: true },
    { d: "M12 13.75a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "solid" },
  ],
});
