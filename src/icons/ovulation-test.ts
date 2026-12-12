import { createIcon } from "../core/createIcon";

export const OvulationTestIcon = /* @__PURE__ */ createIcon({
  name: "ovulation-test",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M4.75 14H19.25a2.25 2.25 0 0 1 2.25 2.25V16.25a2.25 2.25 0 0 1 -2.25 2.25H4.75a2.25 2.25 0 0 1 -2.25 -2.25V16.25a2.25 2.25 0 0 1 2.25 -2.25Z", shape: "solid" },
    { d: "M7.5 14L7.5 18.5", shape: "cut" },
    { d: "M13 15.5L13 17", accent: true, shape: "cut" },
    { d: "M16.5 15.5L16.5 17", accent: true, shape: "cut" },
    { d: "M12 3a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0 -7.5", shape: "solid" },
    { d: "M13.25 5.75h.01", shape: "cut" },
  ],
});
