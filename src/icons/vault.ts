import { createIcon } from "../core/createIcon";

export const VaultIcon = /* @__PURE__ */ createIcon({
  name: "vault",
  category: "finance",
  accent: "turn",
  nodes: [
    { d: "M6.5 4H17.5a3 3 0 0 1 3 3V16a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V7a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M7 19L7 20.5" },
    { d: "M17 19L17 20.5" },
    { d: "M12 10a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "cut" },
    { d: "M12 10L12 7.25", accent: true, shape: "cut" },
    { d: "M13.5 11.5L16.25 11.5", accent: true, shape: "cut" },
    { d: "M12 13L12 15.75", accent: true, shape: "cut" },
    { d: "M10.5 11.5L7.75 11.5", accent: true, shape: "cut" },
  ],
});
