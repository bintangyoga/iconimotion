import { createIcon } from "../core/createIcon";

export const TamponIcon = /* @__PURE__ */ createIcon({
  name: "tampon",
  category: "women",
  accent: "swing",
  nodes: [
    { d: "M9.5 6a2.5 2.5 0 0 1 5 0v8.5h-5Z", shape: "solid" },
    { d: "M9.5 8L14.5 8", shape: "cut" },
    { d: "M12 14.5v2.5c0 1.5.9 2.4 2.5 3.5", accent: true },
  ],
});
