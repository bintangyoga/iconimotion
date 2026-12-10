import { createIcon } from "../core/createIcon";

export const ScalingIcon = /* @__PURE__ */ createIcon({
  name: "scaling",
  category: "design",
  accent: "nudge-up-right",
  nodes: [
    { d: "M11 3.5H6A2.5 2.5 0 0 0 3.5 6v12A2.5 2.5 0 0 0 6 20.5h12a2.5 2.5 0 0 0 2.5-2.5v-5" },
    { d: "M13.5 14.5L10.5 14.5Q9.5 14.5 9.5 13.5L9.5 10.5" },
    { d: "M9.75 14.25L20 4", accent: true },
    { d: "M15 3.5L19 3.5Q20.5 3.5 20.5 5L20.5 9", accent: true },
  ],
});
