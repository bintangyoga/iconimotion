import { createIcon } from "../core/createIcon";

export const RemoteControlIcon = /* @__PURE__ */ createIcon({
  name: "remote-control",
  category: "devices",
  accent: "pulse",
  amplitude: 2.6,
  nodes: [
    { d: "M10 2.5H14a3 3 0 0 1 3 3V18.5a3 3 0 0 1 -3 3H10a3 3 0 0 1 -3 -3V5.5a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M10 13.5h.01", shape: "cut" },
    { d: "M14 13.5h.01", shape: "cut" },
    { d: "M10 17h.01", shape: "cut" },
    { d: "M14 17h.01", shape: "cut" },
    { d: "M12 5.75a2 2 0 1 1 0 4a2 2 0 1 1 0 -4", accent: true, shape: "cut" },
  ],
});
