import { createIcon } from "../core/createIcon";

export const ProtractorIcon = /* @__PURE__ */ createIcon({
  name: "protractor",
  category: "education",
  accent: "needle",
  nodes: [
    { d: "M3.5 17.5A8.5 8.5 0 0 1 20.5 17.5Z", shape: "solid" },
    { d: "M9 17.5A3 3 0 0 1 15 17.5Z", shape: "hole" },
    { d: "M7.67 15L6.46 14.3", shape: "cut" },
    { d: "M9.5 13.17L8.8 11.96", shape: "cut" },
    { d: "M14.5 13.17L15.2 11.96", shape: "cut" },
    { d: "M16.33 15L17.54 14.3", shape: "cut" },
    { d: "M12 17.5L12 11.5", accent: true, shape: "cut" },
  ],
});
