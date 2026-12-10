import { createIcon } from "../core/createIcon";

export const MeetingIcon = /* @__PURE__ */ createIcon({
  name: "meeting",
  category: "people",
  accent: "lift",
  nodes: [
    { d: "M5.5 7.5a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "solid" },
    { d: "M2.5 15.5A3 3 0 0 1 7 12.9" },
    { d: "M18.5 7.5a1.75 1.75 0 1 1 0 3.5a1.75 1.75 0 1 1 0 -3.5", shape: "solid" },
    { d: "M17 12.9A3 3 0 0 1 21.5 15.5" },
    { d: "M12 4.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "solid" },
    { d: "M8 15.5A4 4 0 0 1 16 15.5", accent: true },
    { d: "M3 15.5L21 15.5" },
    { d: "M6.5 15.5L6.5 20.5" },
    { d: "M17.5 15.5L17.5 20.5" },
  ],
});
