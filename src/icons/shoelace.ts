import { createIcon } from "../core/createIcon";

export const ShoelaceIcon = /* @__PURE__ */ createIcon({
  name: "shoelace",
  category: "clothing",
  accent: "wiggle",
  nodes: [
    { d: "M3 10.5h3.5l3 2.5 7.25 2.25a3.75 3.75 0 0 1 2.75 3.6v.15a1.5 1.5 0 0 1-1.5 1.5H4.5A1.5 1.5 0 0 1 3 19Z", shape: "solid" },
    { d: "M3 18L19.4 18", shape: "cut" },
    { d: "M10.5 10.5C8.5 6.5 5.5 6.75 5.75 8.25S8.5 10.25 10.5 10.5Z", accent: true, shape: "solid" },
    { d: "M10.5 10.5c2-4 5-3.75 4.75-2.25S12.5 10.25 10.5 10.5Z", accent: true, shape: "solid" },
    { d: "M11.5 11.25L13.25 13.25", accent: true },
  ],
});
