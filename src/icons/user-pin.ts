import { createIcon } from "../core/createIcon";

export const UserPinIcon = /* @__PURE__ */ createIcon({
  name: "user-pin",
  category: "people",
  accent: "bounce",
  nodes: [
    { d: "M3.5 20A6.5 6.5 0 0 1 12.54 14.02" },
    { d: "M10 4.5a3.5 3.5 0 1 1 0 7a3.5 3.5 0 1 1 0 -7", shape: "solid" },
    { d: "M17.5 21.45C17.5 21.45 13.93 18.48 13.93 15.4A3.58 3.58 0 0 1 21.07 15.4C21.07 18.48 17.5 21.45 17.5 21.45Z", accent: true, shape: "solid" },
    { d: "M17.5 15.8h.01", shape: "cut" },
  ],
});
