import { createIcon } from "../core/createIcon";

export const ChildSafetyIcon = /* @__PURE__ */ createIcon({
  name: "child-safety",
  category: "baby",
  accent: "pulse",
  nodes: [
    { d: "M12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6.9a1.2 1.2 0 0 1 .8-1.1Z", shape: "solid" },
    { d: "M12 9.5a3.25 3.25 0 1 1 0 6.5a3.25 3.25 0 1 1 0 -6.5", accent: true, shape: "cut" },
    { d: "M12 9.5c0-1.2 1.2-1.8 2.2-1.2", accent: true, shape: "cut" },
    { d: "M10.75 12.75h.01", accent: true, shape: "cut" },
    { d: "M13.25 12.75h.01", accent: true, shape: "cut" },
  ],
});
