# Lab 41-44: Cross-Browser Testing & Performance Optimization

**Course Outcome:** CO6  
**Objective:** Test a responsive college event webpage across browsers and screen sizes, identify compatibility issues, and optimize images, CSS, and media resources for faster loading.

## Optimization Summary
- **Responsive Images (`<picture>` + `srcset` + `sizes`):** Delivers `400w`, `800w`, or `1200w` assets based on viewport width instead of downloading a single oversized image on mobile.
- **LCP Prioritization:** Uses `<link rel="preload" as="image" fetchpriority="high">` and `fetchpriority="high"` on the hero `<img>` (without `loading="lazy"`).
- **Zero Layout Shift (CLS):** Explicit `width` and `height` attributes plus CSS `aspect-ratio: 16 / 9`.
- **Deferred Offscreen Assets:** `loading="lazy"`, `decoding="async"`, `fetchpriority="low"` on below-the-fold images, and `preload="none"` on `<video>`.
- **Critical CSS:** Minimal above-the-fold layout rules inlined in `<head>` with consolidated external stylesheet.
