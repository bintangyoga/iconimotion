import { createIcon } from "../core/createIcon";

export const SponsoredAdIcon = /* @__PURE__ */ createIcon({
  name: "sponsored-ad",
  category: "marketplace",
  accent: "pulse",
  nodes: [
    { d: "M5.5 5H18.5a3 3 0 0 1 3 3V16a3 3 0 0 1 -3 3H5.5a3 3 0 0 1 -3 -3V8a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M5.75 15.75L8.06 8.82Q8.25 8.25 8.44 8.82L10.75 15.75", accent: true, shape: "cut" },
    { d: "M6.75 13.25L9.75 13.25", accent: true, shape: "cut" },
    { d: "M13.5 8.25v7.5h1.75a3.75 3.75 0 0 0 0-7.5Z", accent: true, shape: "cut" },
  ],
});
