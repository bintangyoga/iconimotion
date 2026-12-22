import * as React from "react";
import type { IconComponent, IconDefinition, IconNode, IconProps, Time, Trigger } from "../types";
import { defined, useIconDefaults } from "./context";
import { play, watch } from "./play";
import { DEFAULTS, EASINGS, injectStyles } from "./styles";

const DEFAULT_TRIGGER: Trigger[] = ["hover", "focus"];

const toLength = (v: number | string) => (typeof v === "number" ? `${v}px` : v);
const toTime = (v: Time) => (typeof v === "number" ? `${v}ms` : v);
const toEasing = (v: string) => (v in EASINGS ? EASINGS[v as keyof typeof EASINGS] : v);

const useIsomorphicInsertionEffect =
  typeof window === "undefined" ? () => {} : (React.useInsertionEffect ?? React.useLayoutEffect);

type Segment = { accent: boolean | number; nodes: { node: IconNode; index: number }[] };

/** Groups consecutive nodes with the same `accent`, so a multi-stroke accent moves as one piece. */
function segment(nodes: IconNode[]): Segment[] {
  const anyAccent = nodes.some((n) => n.accent);
  const out: Segment[] = [];
  nodes.forEach((node, index) => {
    const accent = anyAccent ? node.accent || false : true;
    const last = out[out.length - 1];
    if (last && last.accent === accent) last.nodes.push({ node, index });
    else out.push({ accent, nodes: [{ node, index }] });
  });
  return out;
}

/** The icon's own pivot and amplitude, as variables on its accent groups. */
function motionStyle({ pivot, amplitude }: IconDefinition): React.CSSProperties | undefined {
  if (!pivot && amplitude === undefined) return undefined;
  return {
    ...(pivot && { "--_imb": "view-box", "--_imo": `${pivot[0]}px ${pivot[1]}px` }),
    ...(amplitude !== undefined && { "--_ima": amplitude }),
  } as React.CSSProperties;
}

const kebabToPascal = (name: string) =>
  name.replace(/(^|[-_\s]+)([a-z0-9])/gi, (_, __, c: string) => c.toUpperCase());

/**
 * Turns an icon definition into a React component. Use it for your own icons
 * too: they get the same theming and motion as the built-in set.
 *
 * ```tsx
 * const Rocket = createIcon({ name: "rocket", accent: "lift", nodes: [{ d: "M..." }] });
 * ```
 */
const isBody = (n: IconNode) => n.shape === "solid" || n.shape === "inset";
const cutsOut = (n: IconNode) => n.shape === "cut" || n.shape === "hole" || n.shape === "inset";

export function createIcon(definition: IconDefinition): IconComponent {
  const segments = segment(definition.nodes);
  const lastIndex = definition.nodes.length - 1;
  const hasCuts = definition.nodes.some(cutsOut);
  const ownMotion = motionStyle(definition);

  const Icon = React.forwardRef<SVGSVGElement, IconProps>(function Icon(props, forwardedRef) {
    const inherited = useIconDefaults();
    const {
      size,
      color,
      strokeWidth,
      absoluteStrokeWidth,
      strokeLinecap,
      strokeLinejoin,
      fill,
      variant,
      secondaryColor,
      secondaryOpacity,
      trigger,
      entrance,
      accent,
      duration,
      accentDuration,
      delay,
      stagger,
      easing,
      reducedMotion,
      once,
      active,
      title,
      className,
      style,
      children,
      onAnimationEnd,
      injectStyles: shouldInject,
      nonce,
      ...svgProps
    } = { ...inherited, ...defined(props) } as IconProps & typeof inherited;

    useIsomorphicInsertionEffect(() => {
      if (shouldInject !== false) injectStyles(nonce);
    }, [shouldInject, nonce]);

    const localRef = React.useRef<SVGSVGElement | null>(null);

    React.useEffect(() => {
      if (localRef.current) watch(localRef.current.ownerDocument);
    }, []);

    // Also plays on `active`, so a short-lived state still finishes the motion.
    React.useEffect(() => {
      if (active && localRef.current) play(localRef.current);
    }, [active]);

    const accentName = accent ?? definition.accent;
    // Pivot and amplitude are tuned for the icon's own accent, not for an override.
    const groupStyle = accentName === definition.accent ? ownMotion : undefined;

    const filled = variant === "filled";
    const duotone = variant === "duotone";
    const maskId = `im${React.useId().replace(/[^\w-]/g, "")}`;
    const masked = filled && hasCuts;

    const triggers = trigger === undefined ? DEFAULT_TRIGGER : Array.isArray(trigger) ? trigger : [trigger];
    const has = (t: Trigger) => triggers.includes(t);
    // Solid shapes have no stroke to draw in, so `filled` fades in instead.
    const entranceStyle = filled && (entrance ?? "draw") === "draw" ? "fade" : (entrance ?? "draw");
    const wantsInView = has("inView") && entranceStyle !== "none";
    const playOnce = once !== false;

    const setRef = React.useCallback(
      (el: SVGSVGElement | null) => {
        localRef.current = el;
        if (typeof forwardedRef === "function") forwardedRef(el);
        else if (forwardedRef) forwardedRef.current = el;
      },
      [forwardedRef],
    );

    const [inView, setInView] = React.useState(false);
    const [entered, setEntered] = React.useState(false);

    React.useEffect(() => {
      if (!wantsInView) return;
      const el = localRef.current;
      if (!el || typeof IntersectionObserver === "undefined") {
        setInView(true);
        return;
      }
      const io = new IntersectionObserver(
        ([entry]) => {
          if (!entry) return;
          if (entry.isIntersecting) {
            setInView(true);
            if (playOnce) io.disconnect();
          } else if (!playOnce) {
            setInView(false);
            setEntered(false);
          }
        },
        { threshold: 0.4 },
      );
      io.observe(el);
      return () => io.disconnect();
    }, [wantsInView, playOnce]);

    const entering = entranceStyle !== "none" && !entered && (has("mount") || (wantsInView && inView));
    const waiting = wantsInView && !inView;

    const vars: Record<string, string> = {};
    if (size !== undefined) vars["--im-size"] = toLength(size);
    if (color !== undefined) vars["--im-color"] = color;
    if (strokeWidth !== undefined) vars["--im-stroke-width"] = String(strokeWidth);
    if (strokeLinecap !== undefined) vars["--im-linecap"] = strokeLinecap;
    if (strokeLinejoin !== undefined) vars["--im-linejoin"] = strokeLinejoin;
    if (fill !== undefined) vars["--im-fill"] = fill;
    if (secondaryColor !== undefined) vars["--im-secondary"] = secondaryColor;
    if (secondaryOpacity !== undefined) vars["--im-secondary-opacity"] = String(secondaryOpacity);
    if (duration !== undefined) vars["--im-duration"] = toTime(duration);
    if (accentDuration !== undefined) vars["--im-accent-duration"] = toTime(accentDuration);
    if (delay !== undefined) vars["--im-delay"] = toTime(delay);
    if (stagger !== undefined) vars["--im-stagger"] = toTime(stagger);
    if (easing !== undefined) vars["--im-easing"] = toEasing(easing);

    const labelled = Boolean(title) || svgProps["aria-label"] !== undefined || svgProps["aria-labelledby"] !== undefined;
    const pixelSize = typeof size === "number" ? size : DEFAULTS.size;
    const vectorEffect = absoluteStrokeWidth ? "non-scaling-stroke" : undefined;

    const handleAnimationEnd = (event: React.AnimationEvent<SVGSVGElement>) => {
      onAnimationEnd?.(event);
      if (!entering) return;
      const target = event.target as Element;
      const isLastStroke = target.getAttribute?.("data-im-last") !== null && event.animationName === "im-draw";
      const isFade = target === event.currentTarget && event.animationName.startsWith("im-fade");
      if (isLastStroke || isFade) setEntered(true);
    };

    let accentIndex = 0;
    const renderNode = ({ node, index }: { node: IconNode; index: number }, inAccent: boolean) => {
      const j = inAccent ? accentIndex++ : undefined;
      const nodeStyle = { "--im-i": index, ...(j === undefined ? null : { "--im-j": j }) } as React.CSSProperties;
      if (filled && isBody(node)) {
        const order = j && accentName === "redraw" ? ({ "--im-j": j } as React.CSSProperties) : undefined;
        return <path key={index} d={node.d} className="im-s" vectorEffect={vectorEffect} style={order} />;
      }
      if (filled && cutsOut(node)) {
        // Drawn in the mask; kept here unpainted so the accent group keeps the same box.
        return <path key={index} d={node.d} className="im-c" />;
      }
      const stroke = (
        <path
          key={index}
          d={node.d}
          pathLength={1}
          className={node.filled ? "im-p im-k" : node.fillable ? "im-p im-f" : "im-p"}
          vectorEffect={vectorEffect}
          data-im-last={index === lastIndex ? "" : undefined}
          style={nodeStyle}
        />
      );
      if (duotone && isBody(node)) {
        return (
          <React.Fragment key={index}>
            <path d={node.d} className="im-t" style={nodeStyle} />
            {stroke}
          </React.Fragment>
        );
      }
      return stroke;
    };

    // Filled cut-outs: a luminance mask that mirrors the accent groups, so cut
    // details move and redraw exactly like the strokes they stand for.
    let maskAccentIndex = 0;
    const renderMaskNode = ({ node, index }: { node: IconNode; index: number }, inAccent: boolean) => {
      const j = inAccent ? maskAccentIndex++ : 0;
      if (!cutsOut(node)) return <path key={index} d={node.d} fill="none" stroke="none" />;
      return (
        <path
          key={index}
          d={node.d}
          pathLength={1}
          className="im-p"
          fill={node.shape === "hole" ? "#000" : "none"}
          stroke="#000"
          vectorEffect={vectorEffect}
          style={{ "--im-i": index, "--im-j": j } as React.CSSProperties}
        />
      );
    };

    const body = segments.map((seg, i) =>
      seg.accent ? (
        <g key={i} className="im-a" style={groupStyle}>
          {seg.nodes.map((n) => renderNode(n, true))}
        </g>
      ) : (
        seg.nodes.map((n) => renderNode(n, false))
      ),
    );

    return (
      <svg
        ref={setRef}
        xmlns="http://www.w3.org/2000/svg"
        viewBox="0 0 24 24"
        width={pixelSize}
        height={pixelSize}
        fill="none"
        stroke="currentColor"
        strokeWidth={typeof strokeWidth === "number" ? strokeWidth : DEFAULTS.strokeWidth}
        strokeLinecap="round"
        strokeLinejoin="round"
        role={labelled ? "img" : undefined}
        aria-hidden={labelled ? undefined : true}
        focusable="false"
        {...svgProps}
        className={className ? `im ${className}` : "im"}
        style={{ ...vars, ...style } as React.CSSProperties}
        data-im-icon={definition.name}
        data-im-variant={variant && variant !== "outline" ? variant : undefined}
        data-im-accent={accentName}
        data-im-entrance={entranceStyle}
        data-im-enter={entering ? "" : undefined}
        data-im-wait={waiting ? "" : undefined}
        data-im-hover={has("hover") ? "" : undefined}
        data-im-focus={has("focus") ? "" : undefined}
        data-im-loop={has("loop") ? "" : undefined}
        data-im-active={active ? "" : undefined}
        data-im-rm={reducedMotion && reducedMotion !== "user" ? reducedMotion : undefined}
        onAnimationEnd={handleAnimationEnd}
      >
        {title ? <title>{title}</title> : null}
        {masked ? (
          <>
            <mask id={maskId} maskUnits="userSpaceOnUse" x="-4" y="-4" width="32" height="32">
              <rect x="-4" y="-4" width="32" height="32" fill="#fff" stroke="none" />
              {segments.map((seg, i) =>
                seg.accent ? (
                  <g key={i} className="im-a" style={groupStyle}>
                    {seg.nodes.map((n) => renderMaskNode(n, true))}
                  </g>
                ) : (
                  seg.nodes.map((n) => renderMaskNode(n, false))
                ),
              )}
            </mask>
            <g mask={`url(#${maskId})`}>{body}</g>
          </>
        ) : (
          body
        )}
        {children}
      </svg>
    );
  }) as IconComponent;

  Icon.displayName = `${kebabToPascal(definition.name)}Icon`;
  Icon.iconName = definition.name;
  Icon.category = definition.category;
  Icon.accent = definition.accent;
  return Icon;
}

/** Identity helper that type-checks an icon definition. */
export const defineIcon = (definition: IconDefinition): IconDefinition => definition;
