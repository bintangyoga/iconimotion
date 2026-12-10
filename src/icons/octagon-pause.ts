import { createIcon } from "../core/createIcon";

export const OctagonPauseIcon = /* @__PURE__ */ createIcon({
  name: "octagon-pause",
  category: "status",
  accent: "pulse",
  nodes: [
    { d: "M12 3.32L14 3.32Q15.6 3.32 16.73 4.45L19.55 7.27Q20.68 8.4 20.68 10L20.68 14Q20.68 15.6 19.55 16.73L16.73 19.55Q15.6 20.68 14 20.68L10 20.68Q8.4 20.68 7.27 19.55L4.45 16.73Q3.32 15.6 3.32 14L3.32 10Q3.32 8.4 4.45 7.27L7.27 4.45Q8.4 3.32 10 3.32Z", shape: "solid" },
    { d: "M10 8.75L10 15.25", accent: true, shape: "cut" },
    { d: "M14 8.75L14 15.25", accent: true, shape: "cut" },
  ],
});
