import { createIcon } from "../core/createIcon";

export const FocusIcon = /* @__PURE__ */ createIcon({
  name: "focus",
  category: "media",
  accent: "pop",
  nodes: [
    { d: "M3.5 8L3.5 5.5Q3.5 3.5 5.5 3.5L8 3.5" },
    { d: "M16 3.5L18.5 3.5Q20.5 3.5 20.5 5.5L20.5 8" },
    { d: "M20.5 16L20.5 18.5Q20.5 20.5 18.5 20.5L16 20.5" },
    { d: "M8 20.5L5.5 20.5Q3.5 20.5 3.5 18.5L3.5 16" },
    { d: "M12 8.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
  ],
});
