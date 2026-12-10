import { createIcon } from "../core/createIcon";

export const KeyholeIcon = /* @__PURE__ */ createIcon({
  name: "keyhole",
  category: "security",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M10.63 12.13A2.75 2.75 0 1 1 13.38 12.13L14.25 16.5H9.75Z", accent: true, shape: "cut" },
  ],
});
