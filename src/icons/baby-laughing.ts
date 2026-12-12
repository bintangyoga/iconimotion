import { createIcon } from "../core/createIcon";

export const BabyLaughingIcon = /* @__PURE__ */ createIcon({
  name: "baby-laughing",
  category: "baby",
  accent: "bounce",
  nodes: [
    { d: "M12 5.5a7.5 7.5 0 1 1 0 15a7.5 7.5 0 1 1 0 -15", shape: "solid" },
    { d: "M12 5.5c0-2 2-3 3.5-2" },
    { d: "M8 12.5A1.25 1.25 0 0 1 10.5 12.5", shape: "cut" },
    { d: "M13.5 12.5A1.25 1.25 0 0 1 16 12.5", shape: "cut" },
    { d: "M8.75 15h6.5a3.25 3.25 0 0 1-6.5 0Z", accent: true, shape: "cut" },
  ],
});
