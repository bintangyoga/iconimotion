import { createIcon } from "../core/createIcon";

export const RocketIcon = /* @__PURE__ */ createIcon({
  name: "rocket",
  category: "general",
  accent: "lift",
  nodes: [
    { d: "M12 2.5c3 2.2 4.5 5.4 4.5 9.5v4h-9v-4c0-4.1 1.5-7.3 4.5-9.5Z", shape: "solid" },
    { d: "M12 7.75a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "cut" },
    { d: "M7.5 12.5 5 15v4l2.5-2.5", shape: "solid" },
    { d: "M16.5 12.5L19 15L19 19L16.5 16.5", shape: "solid" },
    { d: "M10.5 18.5L10.5 20.5" },
    { d: "M13.5 18.5L13.5 21.5" },
  ],
});
