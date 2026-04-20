# Design System

## Breakpoints (Mobile-First)

| Name | Width | Use |
|------|-------|-----|
| mobile | 375px | Default styles |
| tablet | 768px | min-width: 768px |
| desktop | 1024px | min-width: 1024px |
| wide | 1440px | min-width: 1440px |

Always use `min-width` queries. Never `max-width` (that's desktop-first).

## Typography Scale

| Element | Size | Line Height | Weight |
|---------|------|-------------|--------|
| h1 | 2.25rem | 2.5rem | 700 |
| h2 | 1.875rem | 2.25rem | 600 |
| h3 | 1.5rem | 2rem | 600 |
| h4 | 1.25rem | 1.75rem | 500 |
| body | 1rem | 1.5rem | 400 |
| small | 0.875rem | 1.25rem | 400 |

Fonts: Inter (primary), JetBrains Mono (code), system-ui (fallback).
Max line length: 75 characters.

## Spacing Scale (4px base)

4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96

Container padding: 16px mobile / 24px tablet / 32px desktop.
Section gaps: 48px mobile / 64px desktop.

## Animation Rules

| Type | Duration | Easing |
|------|----------|--------|
| Micro (hover, press) | 150ms | cubic-bezier(0.4, 0, 0.2, 1) |
| Normal (transitions) | 300ms | cubic-bezier(0.4, 0, 0.2, 1) |
| Emphasis (modals) | 500ms | cubic-bezier(0.4, 0, 0.2, 1) |

Required animations:
- Button hover/press feedback
- Page transitions (fade)
- Modal open/close
- Toast notifications
- Loading skeletons
- List item enter/exit

Always respect `prefers-reduced-motion`.

## Performance Budgets

| Metric | Target |
|--------|--------|
| FCP | < 1.5s |
| LCP | < 2.5s |
| CLS | < 0.1 |
| TBT | < 200ms |
| Bundle | < 250KB gzipped |

## Anti-Patterns (NEVER DO)

1. Never use `overflow:hidden` on body — breaks sticky elements
2. Never set fixed heights on text containers — breaks with dynamic content
3. Never use absolute pixel widths on containers — breaks responsiveness
4. Never truncate text mid-word — use `word-break: break-word`
5. Never stack more than 3 z-index layers without documenting
6. Never use color alone to convey meaning — add icons or text
7. Never auto-play video/audio without user consent

## Component Pre-Flight Checklist

Before shipping any component:
- [ ] Works at 375px (no overflow)
- [ ] Works at 1440px (no awkward spacing)
- [ ] Touch targets >= 44px on mobile
- [ ] Color contrast >= 4.5:1 (WCAG AA)
- [ ] Focus ring visible on keyboard navigation
- [ ] Loading state implemented
- [ ] Error state implemented
- [ ] Empty state implemented
- [ ] Animations respect prefers-reduced-motion
