import { createIcon } from "../core/createIcon";

export const IncognitoIcon = /* @__PURE__ */ createIcon({
  name: "incognito",
  category: "people",
  accent: "blink",
  nodes: [
    { d: "M6.5 9.5L8.05 5.61Q8.5 4.5 9.7 4.5L14.3 4.5Q15.5 4.5 15.95 5.61L17.5 9.5" },
    { d: "M3 9.75L21 9.75" },
    { d: "M7.5 12.75a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", accent: true, shape: "solid" },
    { d: "M16.5 12.75a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", accent: true, shape: "solid" },
    { d: "M10.5 15.5a1.5 1.5 0 0 1 3 0" },
  ],
});
