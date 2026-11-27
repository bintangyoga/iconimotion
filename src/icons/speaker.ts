import { createIcon } from "../core/createIcon";

export const SpeakerIcon = /* @__PURE__ */ createIcon({
  name: "speaker",
  category: "devices",
  accent: "pulse",
  nodes: [
    { d: "M8 2.5H16a3 3 0 0 1 3 3V18.5a3 3 0 0 1 -3 3H8a3 3 0 0 1 -3 -3V5.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M12 11a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", accent: true, shape: "cut" },
    { d: "M12 7h.01", shape: "cut" },
  ],
});
