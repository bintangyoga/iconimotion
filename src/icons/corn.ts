import { createIcon } from "../core/createIcon";

export const CornIcon = /* @__PURE__ */ createIcon({
  name: "corn",
  category: "food",
  accent: "wiggle",
  nodes: [
    { d: "M12 2.75a3.75 6.5 0 1 1 0 13a3.75 6.5 0 1 1 0 -13", accent: true, shape: "solid" },
    { d: "M12 4.5L12 14", accent: true, shape: "cut" },
    { d: "M9.2 7.5L14.8 7.5", accent: true, shape: "cut" },
    { d: "M8.8 11L15.2 11", accent: true, shape: "cut" },
    { d: "M12 20.5C8.3 20 6 16.6 6 11.5c3 1.5 5 4.6 6 9Z", shape: "solid" },
    { d: "M12 20.5c3.7-.5 6-3.9 6-9-3 1.5-5 4.6-6 9Z", shape: "solid" },
  ],
});
