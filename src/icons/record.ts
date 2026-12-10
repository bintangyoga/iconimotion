import { createIcon } from "../core/createIcon";

export const RecordIcon = /* @__PURE__ */ createIcon({
  name: "record",
  category: "media",
  accent: "pulse",
  nodes: [
    { d: "M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0 -18" },
    { d: "M12 8a4 4 0 1 1 0 8a4 4 0 1 1 0 -8", accent: true, filled: true, shape: "solid" },
  ],
});
