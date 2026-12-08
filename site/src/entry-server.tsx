import { IconiMotion, type IconName, iconimotionCss } from "iconimotion";
import { renderToStaticMarkup, renderToString } from "react-dom/server";
import { App } from "./App";
import { headTags, metaFor, parseRoute } from "./seo";

export { ALIASES } from "./aliases";
export { staticSvg } from "./svg";

export { iconNames } from "iconimotion";
export { CATEGORIES, FAQ, PROPS_TABLE, SITE_URL, VERSION, categoryOf, componentName } from "./data";
export { icons } from "iconimotion";
export {
  ALTERNATIVES_INTRO,
  ALTERNATIVES_PATH,
  COMPARE_COLUMNS,
  COMPARE_ROWS,
  PICK_ICONIMOTION,
  PICK_OTHER,
  categoryCopy,
  categoryPath,
} from "./content";

/** Matches the id iconimotion's injectStyles looks for, so the client does not add a second copy. */
const STYLE_ID = "iconimotion-styles";

export function render(path: string): { html: string; head: string; status: number } {
  const route = parseRoute(path);
  const head = `${headTags(metaFor(route))}\n    <style id="${STYLE_ID}">${iconimotionCss}</style>`;
  return { html: renderToString(<App path={path} />), head, status: route.kind === "404" ? 404 : 200 };
}

/** Static SVG markup of one icon, for generated images. */
export function iconSvg(name: IconName, props: Record<string, unknown> = {}): string {
  return renderToStaticMarkup(<IconiMotion name={name} trigger="none" {...props} />);
}
