import { createIcon } from "../core/createIcon";

export const PersonStandingIcon = /* @__PURE__ */ createIcon({
  name: "person-standing",
  category: "people",
  accent: "lift",
  nodes: [
    { d: "M12 2.75a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "solid" },
    { d: "M12 9L12 14" },
    { d: "M7.5 13L11.1 9.8Q12 9 12.9 9.8L16.5 13" },
    { d: "M9 20.5L11.5 15.09Q12 14 12.5 15.09L15 20.5" },
  ],
});
