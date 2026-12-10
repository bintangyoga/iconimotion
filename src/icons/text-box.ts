import { createIcon } from "../core/createIcon";

export const TextBoxIcon = /* @__PURE__ */ createIcon({
  name: "text-box",
  category: "text",
  accent: "lift",
  nodes: [
    { d: "M6.5 3.5H17.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6.5a3 3 0 0 1 -3 -3V6.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M8 8.5L16 8.5", accent: true, shape: "cut" },
    { d: "M12 8.5L12 16", accent: true, shape: "cut" },
  ],
});
