import { createIcon } from "../core/createIcon";

export const KioskIcon = /* @__PURE__ */ createIcon({
  name: "kiosk",
  category: "commerce",
  accent: "lift",
  nodes: [
    { d: "M4 8.5c0-2.6 3.6-4.75 8-4.75s8 2.15 8 4.75Z", accent: true, shape: "solid" },
    { d: "M6 8.5L6 19Q6 20.5 7.5 20.5L16.5 20.5Q18 20.5 18 19L18 8.5", shape: "solid" },
    { d: "M9.5 10.75H14.5a1 1 0 0 1 1 1V13.5a1 1 0 0 1 -1 1H9.5a1 1 0 0 1 -1 -1V11.75a1 1 0 0 1 1 -1Z", shape: "cut" },
    { d: "M4 17L20 17" },
  ],
});
