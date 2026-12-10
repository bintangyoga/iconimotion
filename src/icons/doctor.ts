import { createIcon } from "../core/createIcon";

export const DoctorIcon = /* @__PURE__ */ createIcon({
  name: "doctor",
  category: "health",
  accent: "lift",
  nodes: [
    { d: "M12 3.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "solid" },
    { d: "M4.5 21v-1.5a6 6 0 0 1 6-6h3a6 6 0 0 1 6 6V21Z", shape: "solid" },
    { d: "M10 13.5L11.67 16Q12 16.5 12.33 16L14 13.5", shape: "cut" },
    { d: "M16 16L16 19", shape: "cut" },
    { d: "M14.5 17.5L17.5 17.5", shape: "cut" },
  ],
});
