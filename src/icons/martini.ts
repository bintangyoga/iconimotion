import { createIcon } from "../core/createIcon";

export const MartiniIcon = /* @__PURE__ */ createIcon({
  name: "martini",
  category: "food",
  accent: "tilt",
  nodes: [
    { d: "M12 4.5L19.3 4.5Q20.5 4.5 19.68 5.37L12.82 12.63Q12 13.5 11.18 12.63L4.32 5.37Q3.5 4.5 4.7 4.5Z", shape: "solid" },
    { d: "M12 13.5L12 20.5" },
    { d: "M8 20.5L16 20.5" },
    { d: "M14 3L9.5 9.5", accent: true, shape: "cut" },
    { d: "M10.25 7a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "cut" },
  ],
});
