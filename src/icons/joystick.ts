import { createIcon } from "../core/createIcon";

export const JoystickIcon = /* @__PURE__ */ createIcon({
  name: "joystick",
  category: "devices",
  accent: "tilt",
  nodes: [
    { d: "M6 15H18a2 2 0 0 1 2 2V18.5a2 2 0 0 1 -2 2H6a2 2 0 0 1 -2 -2V17a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M16.5 17.75h.01", shape: "cut" },
    { d: "M12 15L12 9.5", accent: true },
    { d: "M12 3.5a3 3 0 1 1 0 6a3 3 0 1 1 0 -6", accent: true, shape: "solid" },
  ],
});
