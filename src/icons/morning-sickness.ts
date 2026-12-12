import { createIcon } from "../core/createIcon";

export const MorningSicknessIcon = /* @__PURE__ */ createIcon({
  name: "morning-sickness",
  category: "pregnancy",
  accent: "nudge-up",
  nodes: [
    { d: "M10 7.5a6.5 6.5 0 1 1 0 13a6.5 6.5 0 1 1 0 -13", shape: "solid" },
    { d: "M7.75 12.75h.01", shape: "cut" },
    { d: "M12.25 12.75h.01", shape: "cut" },
    { d: "M7 16.5C7.53 15.8 7.97 15.8 8.5 16.5C9.03 17.2 9.47 17.2 10 16.5C10.53 15.8 10.97 15.8 11.5 16.5C12.03 17.2 12.47 17.2 13 16.5", shape: "cut" },
    { d: "M16.25 8A2 2 0 0 1 20.25 8", accent: true },
    { d: "M15.5 8L21 8", accent: true },
    { d: "M15.95 5.7L15.07 4.82", accent: true },
    { d: "M18.25 4.75L18.25 3.5", accent: true },
    { d: "M20.55 5.7L21.43 4.82", accent: true },
  ],
});
