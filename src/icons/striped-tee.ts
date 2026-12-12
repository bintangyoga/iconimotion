import { createIcon } from "../core/createIcon";

export const StripedTeeIcon = /* @__PURE__ */ createIcon({
  name: "striped-tee",
  category: "clothing",
  accent: "wiggle",
  nodes: [
    { d: "M15 3.5L18.12 4.6Q19.25 5 19.76 6.08L20.99 8.67Q21.5 9.75 20.4 10.22L19.1 10.78Q18 11.25 18 12.45L18 19.3Q18 20.5 16.8 20.5L7.2 20.5Q6 20.5 6 19.3L6 12.45Q6 11.25 4.9 10.78L3.6 10.22Q2.5 9.75 3.01 8.67L4.24 6.08Q4.75 5 5.88 4.6L9 3.5C9.3 6.83 14.7 6.83 15 3.5Z", shape: "solid" },
    { d: "M6 14L18 14", accent: true, shape: "cut" },
    { d: "M6 17.5L18 17.5", accent: true, shape: "cut" },
  ],
});
