import { createIcon } from "../core/createIcon";

export const CalendarMedicalIcon = /* @__PURE__ */ createIcon({
  name: "calendar-medical",
  category: "health",
  accent: "pulse",
  amplitude: 2.4,
  nodes: [
    { d: "M7 5.5H17a3 3 0 0 1 3 3V17a3 3 0 0 1 -3 3H7a3 3 0 0 1 -3 -3V8.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M4 10L20 10", shape: "cut" },
    { d: "M8.5 3.5L8.5 7.5" },
    { d: "M15.5 3.5L15.5 7.5" },
    { d: "M12 12.5L12 17.5", accent: true, shape: "cut" },
    { d: "M9.5 15L14.5 15", accent: true, shape: "cut" },
  ],
});
