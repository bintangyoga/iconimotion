import { createIcon } from "../core/createIcon";

export const StethoscopeIcon = /* @__PURE__ */ createIcon({
  name: "stethoscope",
  category: "health",
  accent: "swing",
  nodes: [
    { d: "M5 3.5v5a5 5 0 0 0 10 0v-5" },
    { d: "M4 3.5L6 3.5" },
    { d: "M14 3.5L16 3.5" },
    { d: "M10 13.5v2.5a4.5 4.5 0 0 0 9 0v-3" },
    { d: "M19 9a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "solid" },
  ],
});
