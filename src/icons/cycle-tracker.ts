import { createIcon } from "../core/createIcon";

export const CycleTrackerIcon = /* @__PURE__ */ createIcon({
  name: "cycle-tracker",
  category: "women",
  accent: "spin",
  nodes: [
    { d: "M13.48 3.63A8.5 8.5 0 0 1 20.37 10.52" },
    { d: "M20.37 13.48A8.5 8.5 0 0 1 13.48 20.37" },
    { d: "M10.52 20.37A8.5 8.5 0 0 1 3.63 13.48" },
    { d: "M3.63 10.52A8.5 8.5 0 0 1 10.52 3.63", accent: true },
    { d: "M12 2.5a1 1 0 1 1 0 2a1 1 0 1 1 0 -2", filled: true, shape: "solid" },
    { d: "M12 8.85C13.2 10.29 14.2 11.61 14.2 12.85A2.2 2.2 0 0 1 9.8 12.85C9.8 11.61 10.8 10.29 12 8.85Z", shape: "solid" },
  ],
});
