import { createIcon } from "../core/createIcon";

export const RoomTemperatureIcon = /* @__PURE__ */ createIcon({
  name: "room-temperature",
  category: "baby",
  accent: "lift",
  nodes: [
    { d: "M3 11L11.08 4.27Q12 3.5 12.92 4.27L21 11" },
    { d: "M5.5 9.5L5.5 19Q5.5 20.5 7 20.5L17 20.5Q18.5 20.5 18.5 19L18.5 9.5" },
    { d: "M12.96 15.85L12.96 11.39A0.96 0.96 0 0 0 11.04 11.39L11.04 15.85A1.92 1.92 0 1 0 12.96 15.85Z", shape: "solid" },
    { d: "M12 13.5L12 16.5", accent: true, shape: "cut" },
  ],
});
