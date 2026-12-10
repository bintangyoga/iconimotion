import { createIcon } from "../core/createIcon";

export const BroadcastIcon = /* @__PURE__ */ createIcon({
  name: "broadcast",
  category: "media",
  accent: "pulse",
  nodes: [
    { d: "M12 10a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", filled: true, shape: "solid" },
    { d: "M15.54 8.46A5 5 0 0 1 15.54 15.54", accent: true },
    { d: "M18.51 6.54A8.5 8.5 0 0 1 18.51 17.46", accent: true },
    { d: "M8.46 15.54A5 5 0 0 1 8.46 8.46", accent: true },
    { d: "M5.49 17.46A8.5 8.5 0 0 1 5.49 6.54", accent: true },
  ],
});
