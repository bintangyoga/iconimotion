import { createIcon } from "../core/createIcon";

export const SchoolIcon = /* @__PURE__ */ createIcon({
  name: "school",
  category: "education",
  accent: "lift",
  nodes: [
    { d: "M3.5 20.5V11L12 6l8.5 5v9.5Z", shape: "solid" },
    { d: "M2.5 20.5L21.5 20.5", shape: "cut" },
    { d: "M10 20.5V16a2 2 0 0 1 4 0v4.5", shape: "cut" },
    { d: "M12 10a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "cut" },
    { d: "M12 6L12 2.5" },
    { d: "M12 2.5h3.5l-1 1 1 1H12", accent: true },
  ],
});
