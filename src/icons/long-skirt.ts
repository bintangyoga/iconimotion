import { createIcon } from "../core/createIcon";

export const LongSkirtIcon = /* @__PURE__ */ createIcon({
  name: "long-skirt",
  category: "clothing",
  accent: "swing",
  nodes: [
    { d: "M8.25 2.75H15.75L16 5.5C18 9 19.25 14 20.5 20C18 21.75 6 21.75 3.5 20C4.75 14 6 9 8 5.5Z", shape: "solid" },
    { d: "M8 5.5L16 5.5", shape: "cut" },
    { d: "M10.25 8C9.5 12 9 16 9.25 20.25", accent: true, shape: "cut" },
    { d: "M13.75 8C14.5 12 15 16 14.75 20.25", accent: true, shape: "cut" },
  ],
});
