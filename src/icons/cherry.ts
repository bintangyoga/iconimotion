import { createIcon } from "../core/createIcon";

export const CherryIcon = /* @__PURE__ */ createIcon({
  name: "cherry",
  category: "food",
  accent: "swing",
  nodes: [
    { d: "M7.5 13a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M16.5 13.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M7.5 13c1-4 3-6.5 6-8.5" },
    { d: "M16.5 13.5c-.4-3.5-1.2-6.5-3-9" },
    { d: "M13.5 4.5c1.5-1.5 3.5-1.8 5.5-1-1.4 1.6-3.4 1.9-5.5 1Z", accent: true, shape: "solid" },
  ],
});
