import { createIcon } from "../core/createIcon";

export const EyeOffIcon = /* @__PURE__ */ createIcon({
  name: "eye-off",
  category: "general",
  accent: "redraw",
  nodes: [
    { d: "M2.5 12C4.5 8 8 5.5 12 5.5s7.5 2.5 9.5 6.5c-2 4-5.5 6.5-9.5 6.5S4.5 16 2.5 12Z", shape: "solid" },
    { d: "M12 9a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", shape: "cut" },
    { d: "M4 4L20 20", accent: true },
  ],
});
