import { createIcon } from "../core/createIcon";

export const VacuumIcon = /* @__PURE__ */ createIcon({
  name: "vacuum",
  category: "household",
  accent: "nudge-right",
  nodes: [
    { d: "M6 13H9.5a3 3 0 0 1 3 3V17.5a3 3 0 0 1 -3 3H6a3 3 0 0 1 -3 -3V16a3 3 0 0 1 3 -3Z", shape: "solid" },
    { d: "M7.75 16.75h.01", shape: "cut" },
    { d: "M9.5 13V9a4.25 4.25 0 0 1 8.5 0v10" },
    { d: "M15 20.5L21 20.5", accent: true },
  ],
});
