import { createIcon } from "../core/createIcon";

export const PlaypenIcon = /* @__PURE__ */ createIcon({
  name: "playpen",
  category: "baby",
  accent: "redraw",
  nodes: [
    { d: "M3.5 9 8.5 5.5h12v11L15.5 20h-12Z", shape: "solid" },
    { d: "M3.5 9L15 9Q15.5 9 15.91 8.71L20.5 5.5", shape: "cut" },
    { d: "M15.5 9L15.5 20", shape: "cut" },
    { d: "M7.5 9L7.5 20", accent: true, shape: "cut" },
    { d: "M11.5 9L11.5 20", accent: true, shape: "cut" },
    { d: "M3.5 14.5L15.5 14.5", accent: true, shape: "cut" },
  ],
});
