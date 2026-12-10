import { createIcon } from "../core/createIcon";

export const BeakerIcon = /* @__PURE__ */ createIcon({
  name: "beaker",
  category: "education",
  accent: "wiggle",
  nodes: [
    { d: "M5 3.5L19 3.5" },
    { d: "M6.5 3.5v15a2 2 0 0 0 2 2h7a2 2 0 0 0 2-2v-15", shape: "solid" },
    { d: "M6.5 11L17.5 11", shape: "cut" },
    { d: "M6.5 7.5L9.5 7.5", shape: "cut" },
    { d: "M10 15h.01", accent: true, shape: "cut" },
    { d: "M14 16.5h.01", accent: true, shape: "cut" },
  ],
});
