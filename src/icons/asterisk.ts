import { createIcon } from "../core/createIcon";

export const AsteriskIcon = /* @__PURE__ */ createIcon({
  name: "asterisk",
  category: "text",
  accent: "spin",
  nodes: [
    { d: "M12 4L12 20", accent: true },
    { d: "M5.07 8L18.93 16", accent: true },
    { d: "M5.07 16L18.93 8", accent: true },
  ],
});
