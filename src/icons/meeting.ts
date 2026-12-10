import { createIcon } from "../core/createIcon";

export const MeetingIcon = /* @__PURE__ */ createIcon({
  name: "meeting",
  category: "people",
  accent: "lift",
  nodes: [
    { d: "M5.5 5.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M2 14A3.5 3.5 0 0 1 7.14 10.91" },
    { d: "M18.5 5.5a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", shape: "solid" },
    { d: "M16.86 10.91A3.5 3.5 0 0 1 22 14" },
    { d: "M12 4.25a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0 -4.5", accent: true, shape: "solid" },
    { d: "M8 14A4 4 0 0 1 16 14", accent: true },
    { d: "M3 17L21 17" },
    { d: "M6 17L6 20.5" },
    { d: "M18 17L18 20.5" },
  ],
});
