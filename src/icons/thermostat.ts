import { createIcon } from "../core/createIcon";

export const ThermostatIcon = /* @__PURE__ */ createIcon({
  name: "thermostat",
  category: "household",
  accent: "needle",
  nodes: [
    { d: "M8 3.5H16a4.5 4.5 0 0 1 4.5 4.5V16a4.5 4.5 0 0 1 -4.5 4.5H8a4.5 4.5 0 0 1 -4.5 -4.5V8a4.5 4.5 0 0 1 4.5 -4.5Z", shape: "solid" },
    { d: "M12 6.5a4.75 4.75 0 1 1 0 9.5a4.75 4.75 0 1 1 0 -9.5", shape: "cut" },
    { d: "M10.5 17.75L13.5 17.75", shape: "cut" },
    { d: "M12 11.25L13.75 9.5", accent: true, shape: "cut" },
  ],
});
