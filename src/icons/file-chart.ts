import { createIcon } from "../core/createIcon";

export const FileChartIcon = /* @__PURE__ */ createIcon({
  name: "file-chart",
  category: "dashboard",
  accent: "redraw",
  nodes: [
    { d: "M13.5 3.5H7A2.5 2.5 0 0 0 4.5 6v12A2.5 2.5 0 0 0 7 20.5h10a2.5 2.5 0 0 0 2.5-2.5V9.5Z", shape: "solid" },
    { d: "M13.5 3.5L13.5 8.3Q13.5 9.5 14.7 9.5L19.5 9.5", shape: "cut" },
    { d: "M8.5 17L8.5 14.5", accent: true, shape: "cut" },
    { d: "M12 17L12 12.5", accent: true, shape: "cut" },
    { d: "M15.5 17L15.5 15", accent: true, shape: "cut" },
  ],
});
