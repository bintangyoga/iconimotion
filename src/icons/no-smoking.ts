import { createIcon } from "../core/createIcon";

export const NoSmokingIcon = /* @__PURE__ */ createIcon({
  name: "no-smoking",
  category: "pregnancy",
  accent: "redraw",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18", shape: "solid" },
    { d: "M6.75 11.75H17.25a0.75 0.75 0 0 1 0.75 0.75V14.5a0.75 0.75 0 0 1 -0.75 0.75H6.75a0.75 0.75 0 0 1 -0.75 -0.75V12.5a0.75 0.75 0 0 1 0.75 -0.75Z", shape: "cut" },
    { d: "M14.5 11.75L14.5 15.25", shape: "cut" },
    { d: "M16 9.5c-.8-.9.8-1.6 0-2.75", shape: "cut" },
    { d: "M5.64 5.64L18.36 18.36", accent: true, shape: "cut" },
  ],
});
