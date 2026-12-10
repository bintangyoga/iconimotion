import { createIcon } from "../core/createIcon";

export const GarageIcon = /* @__PURE__ */ createIcon({
  name: "garage",
  category: "household",
  accent: "lift",
  nodes: [
    { d: "M3.5 15L3.5 11Q3.5 9.5 4.73 8.63L10.77 4.37Q12 3.5 13.23 4.37L19.27 8.63Q20.5 9.5 20.5 11L20.5 19Q20.5 20.5 19 20.5L5 20.5Q3.5 20.5 3.5 19Z", shape: "solid" },
    { d: "M7.5 20.5L7.5 13Q7.5 12 8.5 12L15.5 12Q16.5 12 16.5 13L16.5 20.5", shape: "cut" },
    { d: "M7.5 15L16.5 15", accent: true, shape: "cut" },
    { d: "M7.5 17.75L16.5 17.75", accent: true, shape: "cut" },
  ],
});
