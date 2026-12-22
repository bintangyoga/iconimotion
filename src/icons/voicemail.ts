import { createIcon } from "../core/createIcon";

export const VoicemailIcon = /* @__PURE__ */ createIcon({
  name: "voicemail",
  category: "communication",
  accent: "redraw",
  nodes: [
    { d: "M7 9a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M17 9a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M7 16L17 16", accent: true },
  ],
});
