---
title: Web design patterns (use cases)
source: intake breakdowns (see each row)
date: 2026-12-01
status: draft
---

# Patterns (the behaviour)

One section per use case: what the user sees, when to use it, and examples we can pull from. Same "Seen in" format as STYLES.md.

## Scroll lock / scroll-stop (pinned sections)

<!-- keywords: scroll lock, scroll stop, pin, sticky section, scrollytelling, scroll jacking, stacked cards on scroll -->
The page stops moving while scrolling drives something else: cards stack, a section pins while its content changes, then the page continues.
Use for: step-by-step stories, product walkthroughs. Avoid on long pages people need to skim.
Seen in:
- react-bits: Scroll Stack (https://reactbits.dev/components/scroll-stack) - cards pin and stack as you scroll
- react-bits: Scroll Expand (https://reactbits.dev/animations/scroll-expand) - media grows to fill the screen as you scroll

## Scroll-driven text

<!-- keywords: scroll reveal, words appear on scroll, scroll velocity, marquee speed, scroll float -->
Text that reveals, floats or speeds up in step with scrolling.
Seen in:
- react-bits: Scroll Reveal, Scroll Float, Scroll Velocity (https://reactbits.dev/text-animations/scroll-reveal)

## Text reveal and text effects

<!-- keywords: split text, typewriter, decrypt, scramble, shiny text, gradient text, headline animation, rotating words -->
Headlines that split into letters, type themselves, decrypt, scramble, shimmer or rotate words.
Seen in:
- react-bits: Split Text, Blur Text, Text Type, Decrypted Text, Scrambled Text, Shiny Text, Gradient Text, Rotating Text, Split Flap Text, Masked Heading (https://reactbits.dev/text-animations/split-text)

## Cursor effects

<!-- keywords: custom cursor, cursor trail, mouse follow, splash cursor, blob cursor, target cursor -->
The cursor leaves trails, splashes fluid, snaps to targets or bends nearby elements.
Use for: portfolios and showy heroes. Skip on touch-first products.
Seen in:
- react-bits: Splash Cursor, Blob Cursor, Target Cursor, Ghost Cursor, Glow Cursor, Swarm Cursor, Pixel Trail, Image Trail, Crosshair (https://reactbits.dev/animations/splash-cursor)

## Animated hero backgrounds

<!-- keywords: animated background, shader background, aurora, particles, waves, gradient mesh, hero background -->
A full-bleed moving background behind the hero copy.
Seen in:
- react-bits: Backgrounds category (about 80 items), for example Aurora, Silk, Beams, Particles, Hyperspeed, Gradient Waves, Dot Grid (https://reactbits.dev/backgrounds/aurora); Background Studio tool exports code, 4K images or loops

## Marquees and logo loops

<!-- keywords: marquee, logo wall, infinite scroll strip, trusted by, ticker -->
An endless strip of logos or words.
Seen in:
- react-bits: Logo Loop, Curved Loop, Text Loop (https://reactbits.dev/animations/logo-loop)

## Carousels and galleries

<!-- keywords: carousel, slider, gallery, 3D gallery, dome gallery, masonry, card swap -->
Seen in:
- react-bits: Circular Carousel, Depth Carousel, Dome Gallery, Circular Gallery, Masonry, Card Swap, Flying Posters (https://reactbits.dev/components/dome-gallery)

## Hover and tilt cards

<!-- keywords: tilt card, hover glow, spotlight card, 3D card, border glow, glare -->
Seen in:
- react-bits: Tilted Card, Spotlight Card, Glare Hover, Border Glow, Electric Border, Star Border, Profile Card (https://reactbits.dev/components/tilted-card)

## Navigation menus

<!-- keywords: menu, nav bar, dock, pill nav, staggered menu, fullscreen menu -->
Seen in:
- react-bits: Dock, Pill Nav, Card Nav, Gooey Nav, Staggered Menu, Bubble Menu, Flowing Menu, Infinite Menu (https://reactbits.dev/components/dock)

## Numbers and counters

<!-- keywords: count up, stats, counter, number ticker, metrics section -->
Seen in:
- react-bits: Count Up, Counter (https://reactbits.dev/text-animations/count-up)

## Entrance animations

<!-- keywords: fade in, appear on scroll, animated content, reveal on view, stagger -->
Seen in:
- react-bits: Animated Content, Fade Content, Animated List, Gradual Blur (https://reactbits.dev/animations/animated-content)
