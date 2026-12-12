import { createIcon } from "../core/createIcon";

export const ReadToBumpIcon = /* @__PURE__ */ createIcon({
  name: "read-to-bump",
  category: "pregnancy",
  accent: "lift",
  nodes: [
    { d: "M7.5 2.5a2.5 2.5 0 1 1 0 5a2.5 2.5 0 1 1 0 -5", shape: "solid" },
    { d: "M4.5 21.5V12a3 3 0 0 1 6 0v.25c4.25.5 7.5 3 7.5 6 0 1.25-.4 2.4-1.1 3.25", shape: "solid" },
    { d: "M17.25 3.72C16.42 3.12 15.41 2.8 14.26 2.8L13.34 2.8L13.34 8.78L14.26 8.78C15.41 8.78 16.42 9.1 17.25 9.7C18.08 9.1 19.09 8.78 20.24 8.78L21.16 8.78L21.16 2.8L20.24 2.8C19.09 2.8 18.08 3.12 17.25 3.72Z", accent: true, shape: "solid" },
    { d: "M17.25 3.72L17.25 9.7", accent: true, shape: "cut" },
  ],
});
