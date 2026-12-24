import { createIcon } from "../core/createIcon";

export const CameraFlipIcon = /* @__PURE__ */ createIcon({
  name: "camera-flip",
  category: "media",
  accent: "spin",
  pivot: [12, 13],
  nodes: [
    { d: "M4 9a2.5 2.5 0 0 1 2.5-2.5h1.4a1 1 0 0 0 .8-.4l1-1.3a1 1 0 0 1 .8-.4h3a1 1 0 0 1 .8.4l1 1.3a1 1 0 0 0 .8.4h1.4A2.5 2.5 0 0 1 20 9v8a2.5 2.5 0 0 1-2.5 2.5h-11A2.5 2.5 0 0 1 4 17Z", shape: "solid" },
    { d: "M8.71 11.8A3.5 3.5 0 0 1 14.68 10.75", accent: true, shape: "cut" },
    { d: "M14.63 8.7L14.67 10.15Q14.68 10.75 14.09 10.63L12.67 10.35", accent: true, shape: "cut" },
    { d: "M15.29 14.2A3.5 3.5 0 0 1 9.32 15.25", accent: true, shape: "cut" },
    { d: "M9.37 17.3L9.33 15.85Q9.32 15.25 9.91 15.37L11.33 15.65", accent: true, shape: "cut" },
  ],
});
