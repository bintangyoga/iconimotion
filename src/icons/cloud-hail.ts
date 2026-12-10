import { createIcon } from "../core/createIcon";

export const CloudHailIcon = /* @__PURE__ */ createIcon({
  name: "cloud-hail",
  category: "weather",
  accent: "nudge-down",
  nodes: [
    { d: "M7.9 16.03A3.69 3.69 0 0 1 7.41 8.65A4.92 4.92 0 0 1 16.92 8.32A3.85 3.85 0 0 1 16.51 16.03Z", shape: "solid" },
    { d: "M8 17.5L7.25 20", accent: true },
    { d: "M16 17.5L15.25 20", accent: true },
    { d: "M11.75 18.25a1.25 1.25 0 1 1 0 2.5a1.25 1.25 0 1 1 0 -2.5", accent: true, shape: "solid" },
  ],
});
