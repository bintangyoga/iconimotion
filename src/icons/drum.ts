import { createIcon } from "../core/createIcon";

export const DrumIcon = /* @__PURE__ */ createIcon({
  name: "drum",
  category: "music",
  accent: "nudge-down",
  nodes: [
    { d: "M12 7.25a8 2.75 0 1 1 0 5.5a8 2.75 0 1 1 0 -5.5", shape: "inset" },
    { d: "M4 10v6.5c0 1.5 3.6 2.75 8 2.75s8-1.25 8-2.75V10", shape: "solid" },
    { d: "M8 12.4L8 18.8", shape: "cut" },
    { d: "M16 12.4L16 18.8", shape: "cut" },
    { d: "M12 12.75L12 19.25", shape: "cut" },
    { d: "M6.5 3L10.5 8.5", accent: true },
    { d: "M17.5 3L13.5 8.5", accent: true },
  ],
});
