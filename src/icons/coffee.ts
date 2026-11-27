import { createIcon } from "../core/createIcon";

export const CoffeeIcon = /* @__PURE__ */ createIcon({
  name: "coffee",
  category: "general",
  accent: "redraw",
  nodes: [
    { d: "M4.5 9.5h12v5a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5Z", shape: "solid" },
    { d: "M16.5 10.5h1.5a2.5 2.5 0 0 1 0 5h-1.5" },
    { d: "M8.5 3.5c-.8 1 .8 2 0 3", accent: true },
    { d: "M12.5 3.5c-.8 1 .8 2 0 3", accent: true },
  ],
});
