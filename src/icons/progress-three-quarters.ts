import { createIcon } from "../core/createIcon";

export const ProgressThreeQuartersIcon = /* @__PURE__ */ createIcon({
  name: "progress-three-quarters",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M12 12V6.5A5.5 5.5 0 1 1 6.5 12Z", accent: true, shape: "cut" },
  ],
});
