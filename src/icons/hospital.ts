import { createIcon } from "../core/createIcon";

export const HospitalIcon = /* @__PURE__ */ createIcon({
  name: "hospital",
  category: "health",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M4 20.5V8.5A1.5 1.5 0 0 1 5.5 7H8V4.5A1.5 1.5 0 0 1 9.5 3h5A1.5 1.5 0 0 1 16 4.5V7h2.5A1.5 1.5 0 0 1 20 8.5v12Z", shape: "solid" },
    { d: "M2.5 20.5L21.5 20.5", shape: "cut" },
    { d: "M12 5L12 9.5", accent: true, shape: "cut" },
    { d: "M9.75 7.25L14.25 7.25", accent: true, shape: "cut" },
    { d: "M10 20.5V17a2 2 0 0 1 4 0v3.5", shape: "cut" },
    { d: "M7 11.5h.01", shape: "cut" },
    { d: "M7 15h.01", shape: "cut" },
    { d: "M17 11.5h.01", shape: "cut" },
    { d: "M17 15h.01", shape: "cut" },
  ],
});
