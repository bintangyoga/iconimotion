import { createIcon } from "../core/createIcon";

export const BlueprintIcon = /* @__PURE__ */ createIcon({
  name: "blueprint",
  category: "construction",
  accent: "redraw",
  nodes: [
    { d: "M8 5H19a2 2 0 0 1 2 2V18a2 2 0 0 1 -2 2H8a2 2 0 0 1 -2 -2V7a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M5.25 4H5.25a2.25 2.25 0 0 1 2.25 2.25V17.75a2.25 2.25 0 0 1 -2.25 2.25H5.25a2.25 2.25 0 0 1 -2.25 -2.25V6.25a2.25 2.25 0 0 1 2.25 -2.25Z", shape: "solid" },
    { d: "M14 9L16.7 9Q17.5 9 17.5 9.8L17.5 15.7Q17.5 16.5 16.7 16.5L11.3 16.5Q10.5 16.5 10.5 15.7L10.5 9.8Q10.5 9 11.3 9Z", accent: true, shape: "cut" },
    { d: "M14 9L14 12.5", accent: true, shape: "cut" },
  ],
});
