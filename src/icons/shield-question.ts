import { createIcon } from "../core/createIcon";

export const ShieldQuestionIcon = /* @__PURE__ */ createIcon({
  name: "shield-question",
  category: "security",
  accent: "tilt",
  nodes: [
    { d: "M12 3.5l6.2 2.3a1.2 1.2 0 0 1 .8 1.1v4.6c0 4.4-3 7.8-7 9-4-1.2-7-4.6-7-9V6.9a1.2 1.2 0 0 1 .8-1.1Z", shape: "solid" },
    { d: "M9.75 9.75a2.25 2.25 0 1 1 3.2 2c-.55.3-.95.8-.95 1.45v.3", accent: true, shape: "cut" },
    { d: "M12 16.25h.01", accent: true, shape: "cut" },
  ],
});
