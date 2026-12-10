import { createIcon } from "../core/createIcon";

export const TrafficLightIcon = /* @__PURE__ */ createIcon({
  name: "traffic-light",
  category: "travel",
  accent: "pulse",
  nodes: [
    { d: "M11 3H13a3 3 0 0 1 3 3V18a3 3 0 0 1 -3 3H11a3 3 0 0 1 -3 -3V6a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 5.75a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", accent: true, shape: "hole" },
    { d: "M12 10.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "hole" },
    { d: "M12 15.25a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "hole" },
    { d: "M5 7.25L8 7.25" },
    { d: "M16 7.25L19 7.25" },
  ],
});
