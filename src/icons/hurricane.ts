import { createIcon } from "../core/createIcon";

export const HurricaneIcon = /* @__PURE__ */ createIcon({
  name: "hurricane",
  category: "weather",
  accent: "spin",
  nodes: [
    { d: "M12 9.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "solid" },
    { d: "M6.5 12a5.5 5.5 0 0 1 5.5-5.5c2.2 0 3.8-1 5-3", accent: true },
    { d: "M17.5 12A5.5 5.5 0 0 1 12 17.5C9.8 17.5 8.2 18.5 7 20.5", accent: true },
  ],
});
