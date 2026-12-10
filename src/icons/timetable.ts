import { createIcon } from "../core/createIcon";

export const TimetableIcon = /* @__PURE__ */ createIcon({
  name: "timetable",
  category: "education",
  accent: "hand",
  nodes: [
    { d: "M12.5 20L6 20Q3.5 20 3.5 17.5L3.5 8Q3.5 5.5 6 5.5L18 5.5Q20.5 5.5 20.5 8L20.5 12.5", shape: "solid" },
    { d: "M3.5 10L20.5 10", shape: "cut" },
    { d: "M8 3.5L8 7.5" },
    { d: "M16 3.5L16 7.5" },
    { d: "M7.5 13.5h.01", shape: "cut" },
    { d: "M11 13.5h.01", shape: "cut" },
    { d: "M7.5 16.75h.01", shape: "cut" },
    { d: "M11 16.75h.01", shape: "cut" },
    { d: "M17.5 14a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M17.5 17.5L18.75 17.5", shape: "cut" },
    { d: "M17.5 17.5L17.5 15.5", accent: true, shape: "cut" },
  ],
});
