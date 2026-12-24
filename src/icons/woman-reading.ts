import { createIcon } from "../core/createIcon";

export const WomanReadingIcon = /* @__PURE__ */ createIcon({
  name: "woman-reading",
  category: "women",
  accent: "pulse",
  nodes: [
    { d: "M12 3.5a2.75 2.75 0 1 1 0 5.5a2.75 2.75 0 1 1 0 -5.5", shape: "solid" },
    { d: "M12 2.6a1.6 0.9 0 1 1 0 1.8a1.6 0.9 0 1 1 0 -1.8", filled: true, shape: "solid" },
    { d: "M12 13.25c-2.2-1.3-5-1.8-8.25-1.5v7.5c3.25-.3 6 .2 8.25 1.5 2.2-1.3 5-1.8 8.25-1.5v-7.5c-3.25-.3-6 .2-8.25 1.5Z", accent: true, shape: "solid" },
    { d: "M12 13.25L12 20.75", accent: true, shape: "cut" },
  ],
});
