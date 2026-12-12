import { createIcon } from "../core/createIcon";

export const ClawMachineIcon = /* @__PURE__ */ createIcon({
  name: "claw-machine",
  category: "commerce",
  accent: "nudge-down",
  nodes: [
    { d: "M4.5 14L4.5 5Q4.5 2.5 7 2.5L17 2.5Q19.5 2.5 19.5 5L19.5 14" },
    { d: "M5.5 14H18.5a2 2 0 0 1 2 2V19.5a2 2 0 0 1 -2 2H5.5a2 2 0 0 1 -2 -2V16a2 2 0 0 1 2 -2Z", shape: "solid" },
    { d: "M7.75 16.5H10.75a0.75 0.75 0 0 1 0.75 0.75V18.5a0.75 0.75 0 0 1 -0.75 0.75H7.75a0.75 0.75 0 0 1 -0.75 -0.75V17.25a0.75 0.75 0 0 1 0.75 -0.75Z", shape: "cut" },
    { d: "M15.5 16.5L15.5 19.25", shape: "cut" },
    { d: "M12 2.5L12 6", accent: true },
    { d: "M12 6c-2 0-3 1.25-3 2.75 0 1 .5 1.75 1.25 2", accent: true },
    { d: "M12 6c2 0 3 1.25 3 2.75 0 1-.5 1.75-1.25 2", accent: true },
  ],
});
