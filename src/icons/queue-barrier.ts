import { createIcon } from "../core/createIcon";

export const QueueBarrierIcon = /* @__PURE__ */ createIcon({
  name: "queue-barrier",
  category: "commerce",
  accent: "swing",
  nodes: [
    { d: "M5 3.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "solid" },
    { d: "M5 6.5L5 20.5" },
    { d: "M2.75 20.5L7.25 20.5" },
    { d: "M19 3.5a1.5 1.5 0 1 1 0 3a1.5 1.5 0 1 1 0 -3", shape: "solid" },
    { d: "M19 6.5L19 20.5" },
    { d: "M16.75 20.5L21.25 20.5" },
    { d: "M5 9.5c3.5 3.25 10.5 3.25 14 0", accent: true },
  ],
});
