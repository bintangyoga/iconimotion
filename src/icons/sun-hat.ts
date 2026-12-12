import { createIcon } from "../core/createIcon";

export const SunHatIcon = /* @__PURE__ */ createIcon({
  name: "sun-hat",
  category: "clothing",
  accent: "lift",
  nodes: [
    { d: "M7 13.5V10.5a5 5 0 0 1 10 0v3c-1.4.5-3.1.75-5 .75s-3.6-.25-5-.75Z", shape: "solid" },
    { d: "M7 10.75c-2.75.6-4.5 1.6-4.5 2.75 0 2 4.25 3.75 9.5 3.75s9.5-1.75 9.5-3.75c0-1.15-1.75-2.15-4.5-2.75v2.75c-1.4.5-3.1.75-5 .75s-3.6-.25-5-.75Z", accent: true, shape: "solid" },
    { d: "M7 11.75L17 11.75", shape: "cut" },
  ],
});
