import { createIcon } from "../core/createIcon";

export const ContactIcon = /* @__PURE__ */ createIcon({
  name: "contact",
  category: "people",
  accent: "lift",
  nodes: [
    { d: "M6 5H18a2.5 2.5 0 0 1 2.5 2.5V18a2.5 2.5 0 0 1 -2.5 2.5H6a2.5 2.5 0 0 1 -2.5 -2.5V7.5a2.5 2.5 0 0 1 2.5 -2.5Z", shape: "solid" },
    { d: "M8 3L8 6.5" },
    { d: "M16 3L16 6.5" },
    { d: "M12 8.25a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", accent: true, shape: "cut" },
    { d: "M8 17.5a4 4 0 0 1 8 0", accent: true, shape: "cut" },
  ],
});
