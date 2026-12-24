import { createIcon } from "../core/createIcon";

export const CompassIcon = /* @__PURE__ */ createIcon({
  name: "compass",
  category: "travel",
  accent: "wiggle",
  amplitude: 3.5,
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M14.35 10.85L13.55 12.48Q13.2 13.2 12.48 13.55L9.22 15.15Q8.5 15.5 8.85 14.78L10.45 11.52Q10.8 10.8 11.52 10.45L14.78 8.85Q15.5 8.5 15.15 9.22Z", accent: true, fillable: true, shape: "cut" },
  ],
});
