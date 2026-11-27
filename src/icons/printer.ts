import { createIcon } from "../core/createIcon";

export const PrinterIcon = /* @__PURE__ */ createIcon({
  name: "printer",
  category: "devices",
  accent: "nudge-down",
  nodes: [
    { d: "M7 8L7 4.5Q7 3.5 8 3.5L16 3.5Q17 3.5 17 4.5L17 8" },
    { d: "M7 17H5.5a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2H17", shape: "solid" },
    { d: "M7 17L7 19.5Q7 20.5 8 20.5L16 20.5Q17 20.5 17 19.5L17 14.5Q17 13.5 16 13.5L8 13.5Q7 13.5 7 14.5Z", accent: true, shape: "inset" },
  ],
});
