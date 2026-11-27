import { createIcon } from "../core/createIcon";

export const DatabaseIcon = /* @__PURE__ */ createIcon({
  name: "database",
  category: "dashboard",
  accent: "lift",
  nodes: [
    { d: "M12 3.25a7.5 2.75 0 1 1 0 5.5a7.5 2.75 0 1 1 0 -5.5", accent: true, shape: "inset" },
    { d: "M4.5 6v12c0 1.5 3.4 2.75 7.5 2.75s7.5-1.25 7.5-2.75V6", shape: "solid" },
    { d: "M4.5 12c0 1.5 3.4 2.75 7.5 2.75s7.5-1.25 7.5-2.75", shape: "cut" },
  ],
});
