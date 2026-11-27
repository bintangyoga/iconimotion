import * as React from "react";
import { type IconName, icons } from "./icons";
import type { IconProps } from "./types";

export interface IconiMotionProps extends IconProps {
  name: IconName;
}

/**
 * Renders a built-in icon by name. Handy for icons chosen from data or a CMS.
 * It includes the whole set, so prefer named imports (`<BellIcon />`) when
 * bundle size matters.
 */
export const IconiMotion = /* @__PURE__ */ React.forwardRef<SVGSVGElement, IconiMotionProps>(function IconiMotion(
  { name, ...props },
  ref,
) {
  const Icon = icons[name];
  if (!Icon) {
    console.warn(`[iconimotion] Unknown icon "${String(name)}".`);
    return null;
  }
  return <Icon ref={ref} {...props} />;
});
