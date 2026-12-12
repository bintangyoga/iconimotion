import { createIcon } from "../core/createIcon";

export const CoatRackIcon = /* @__PURE__ */ createIcon({
  name: "coat-rack",
  category: "clothing",
  accent: "swing",
  nodes: [
    { d: "M12 4.5L12 18.5" },
    { d: "M12 3.15a0.1 0.1 0 1 1 0 0.2a0.1 0.1 0 1 1 0 -0.2" },
    { d: "M12 7.5c-2.25 0-4-1-4-3", accent: true },
    { d: "M12 7.5c2.25 0 4-1 4-3", accent: true },
    { d: "M12 11c-2 0-3.25-.75-3.25-2.25", accent: true },
    { d: "M12 11c2 0 3.25-.75 3.25-2.25", accent: true },
    { d: "M12 18.5L7.5 21" },
    { d: "M12 18.5L16.5 21" },
    { d: "M12 18.5L12 21" },
  ],
});
