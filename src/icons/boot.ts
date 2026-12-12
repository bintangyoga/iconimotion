import { createIcon } from "../core/createIcon";

export const BootIcon = /* @__PURE__ */ createIcon({
  name: "boot",
  category: "clothing",
  accent: "nudge-right",
  nodes: [
    { d: "M5.5 3.5h5.75v8.5l5 1.75a4 4 0 0 1 3.25 3.9V18H5.5Z", shape: "solid" },
    { d: "M5.5 19.38L5.5 20.15Q5.5 20.75 6.1 20.75L9.4 20.75Q10 20.75 10.16 20.17L10.59 18.58Q10.75 18 10.15 18L6.1 18Q5.5 18 5.5 18.6Z", shape: "solid" },
    { d: "M5.5 6.25L11.25 6.25", shape: "cut" },
    { d: "M7.25 8.5L8.28 12.76Q8.4 13.25 8.51 12.76L9.5 8.5", accent: true, shape: "cut" },
  ],
});
