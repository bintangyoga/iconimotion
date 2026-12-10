import { createIcon } from "../core/createIcon";

export const CurtainsIcon = /* @__PURE__ */ createIcon({
  name: "curtains",
  category: "household",
  accent: "swing",
  nodes: [
    { d: "M3 4L21 4" },
    { d: "M5 4v16.5h3.5c0-4.5 1-8 2-10.5V4Z", accent: true, shape: "solid" },
    { d: "M19 4L19 20.5L15.5 20.5C15.5 16 14.5 12.5 13.5 10L13.5 4Z", accent: true, shape: "solid" },
  ],
});
