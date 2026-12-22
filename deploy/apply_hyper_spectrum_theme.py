#!/usr/bin/env python3
"""
apply_hyper_spectrum_theme.py
Applies the Green-Centered Hyper-Spectrum Landscape & Box Flavor Theme to deploy/homepage.html:
1. Green-Centered Spectrum Backdrop behind the entire site (Digital Green #00ff66 at 50% center,
   blending left through Volt Pear -> Solar Gold -> Hyper Amber -> Electric Coral -> Hyper Crimson,
   and right through Hyper Mint -> Electric Cyan -> Laser Azure -> Ultraviolet Indigo -> Hyper Magenta).
2. Hyper-Color Box, Menu, and Window Flavor across all cards, menus, frames, pods, and consoles
   while keeping Digital Green (#00ff66) anchored at the center and theme core.
3. Crisp, high-contrast digital readability in both Dark Obsidian and Light Alabaster modes.
4. Idempotent marker block so re-running cleanly replaces prior theme block without duplication.
"""

import os
import re

HOMEPAGE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'homepage.html')

START_MARKER = '/* === BEGIN GREEN-CENTERED HYPER-SPECTRUM LANDSCAPE THEME === */'
END_MARKER = '/* === END GREEN-CENTERED HYPER-SPECTRUM LANDSCAPE THEME === */'

HYPER_SPECTRUM_CSS = f'''
{START_MARKER}
    /* =========================================================================
       1. GREEN-CENTERED 12-COLOR SPECTRUM BACKDROP (DARK & LIGHT POLARITIES)
       Digital Green (#00ff66) anchored at 50% center, radiating outward:
       Left: Crimson -> Coral -> Amber -> Gold -> Volt Pear -> [GREEN 50%]
       Right: [GREEN 50%] -> Hyper Mint -> Electric Cyan -> Laser Blue -> Violet -> Magenta
       ========================================================================= */
    :root {{
      --hyper-green: #00ff66;
      --hyper-pear: #b8ff00;
      --hyper-gold: #ffd400;
      --hyper-amber: #ff7b00;
      --hyper-coral: #ff385c;
      --hyper-mint: #00ffaa;
      --hyper-cyan: #00f0ff;
      --hyper-blue: #1e90ff;
      --hyper-violet: #a855ff;
      --hyper-magenta: #ff1ec4;
      --spectrum-green-center-rail: linear-gradient(
        90deg,
        #ff0055 0%,
        #ff4d00 10%,
        #ff9900 20%,
        #ffe600 30%,
        #b8ff00 40%,
        #00ff66 50%,
        #00ffaa 60%,
        #00f0ff 70%,
        #1e90ff 80%,
        #8c38ff 90%,
        #ff1ec4 100%
      );
    }}

    /* Dark Mode: Rich Luminous Green-Centered Chromatic Landscape behind the site */
    html:not([data-theme="light"]),
    body:not([data-theme="light"]),
    body[data-theme="dark"],
    body.theme-dark,
    html.theme-dark {{
      background-color: #030907 !important;
      background-image:
        radial-gradient(ellipse 44% 68% at 50% 18%, rgba(0, 255, 102, 0.22) 0%, rgba(0, 255, 102, 0.07) 44%, transparent 74%),
        radial-gradient(ellipse 42% 52% at 32% 16%, rgba(184, 255, 0, 0.14) 0%, transparent 66%),
        radial-gradient(ellipse 42% 52% at 68% 16%, rgba(0, 255, 170, 0.15) 0%, transparent 66%),
        radial-gradient(ellipse 46% 58% at 6% 42%, rgba(255, 123, 0, 0.18) 0%, rgba(255, 56, 92, 0.08) 46%, transparent 72%),
        radial-gradient(ellipse 46% 58% at 94% 42%, rgba(0, 240, 255, 0.19) 0%, rgba(30, 144, 255, 0.09) 46%, transparent 72%),
        radial-gradient(ellipse 44% 55% at 14% 86%, rgba(255, 0, 85, 0.16) 0%, rgba(255, 212, 0, 0.07) 48%, transparent 72%),
        radial-gradient(ellipse 44% 55% at 86% 86%, rgba(255, 30, 196, 0.17) 0%, rgba(168, 85, 255, 0.10) 48%, transparent 72%),
        linear-gradient(
          90deg,
          rgba(255, 0, 85, 0.14) 0%,
          rgba(255, 77, 0, 0.13) 12%,
          rgba(255, 170, 0, 0.12) 24%,
          rgba(210, 255, 0, 0.14) 38%,
          rgba(0, 255, 102, 0.23) 50%,
          rgba(0, 255, 175, 0.15) 62%,
          rgba(0, 240, 255, 0.15) 74%,
          rgba(90, 90, 255, 0.14) 87%,
          rgba(255, 30, 196, 0.15) 100%
        ) !important;
      background-attachment: fixed !important;
      color: #e6fff0 !important;
    }}

    body:not([data-theme="light"]) .wp-site-blocks,
    body:not([data-theme="light"]) main,
    body:not([data-theme="light"]) .entry-content,
    body:not([data-theme="light"]) .wp-block-group,
    body:not([data-theme="light"]) .nexus-terminal,
    body[data-theme="dark"] .nexus-terminal,
    body.theme-dark .nexus-terminal {{
      background: transparent !important;
      background-color: transparent !important;
      color: #e6fff0 !important;
    }}

    /* Light Mode: Bright, Crisp Alabaster Landscape with Luminous Green-Centered Spectrum Mist */
    html[data-theme="light"],
    body[data-theme="light"],
    html.theme-light,
    body.theme-light {{
      background-color: #f3faf6 !important;
      background-image:
        radial-gradient(ellipse 46% 65% at 50% 15%, rgba(0, 230, 102, 0.16) 0%, transparent 70%),
        radial-gradient(ellipse 44% 55% at 8% 36%, rgba(255, 145, 0, 0.12) 0%, transparent 68%),
        radial-gradient(ellipse 44% 55% at 92% 36%, rgba(0, 210, 255, 0.14) 0%, transparent 68%),
        radial-gradient(ellipse 42% 52% at 18% 85%, rgba(255, 45, 105, 0.09) 0%, transparent 70%),
        radial-gradient(ellipse 42% 52% at 82% 85%, rgba(168, 85, 255, 0.11) 0%, transparent 70%),
        linear-gradient(
          90deg,
          rgba(255, 56, 92, 0.07) 0%,
          rgba(255, 153, 0, 0.07) 20%,
          rgba(184, 240, 0, 0.09) 38%,
          rgba(0, 224, 96, 0.14) 50%,
          rgba(0, 229, 255, 0.09) 68%,
          rgba(130, 75, 255, 0.08) 85%,
          rgba(255, 30, 196, 0.07) 100%
        ) !important;
      background-attachment: fixed !important;
      color: #061c10 !important;
    }}

    body[data-theme="light"] .wp-site-blocks,
    body[data-theme="light"] main,
    body[data-theme="light"] .entry-content,
    body[data-theme="light"] .wp-block-group,
    body[data-theme="light"] .nexus-terminal {{
      background: transparent !important;
      background-color: transparent !important;
      color: #061c10 !important;
    }}

    /* =========================================================================
       2. CRISP DIGITAL READABILITY UPGRADE
       Bright, effortless legibility across all dark-mode text & headings
       ========================================================================= */
    body:not([data-theme="light"]) p,
    body:not([data-theme="light"]) li,
    body[data-theme="dark"] p,
    body[data-theme="dark"] li {{
      color: #dffce9 !important;
    }}

    body:not([data-theme="light"]) .welcoming-mind-desc,
    body:not([data-theme="light"]) .tech-feature-box p,
    body:not([data-theme="light"]) .founder-bio p,
    body:not([data-theme="light"]) .skills-list li,
    body:not([data-theme="light"]) .sub-card-desc,
    body:not([data-theme="light"]) .diary-entry-card p,
    body:not([data-theme="light"]) .manifesto-body p {{
      color: #e6fff0 !important;
    }}

    body:not([data-theme="light"]) h1,
    body:not([data-theme="light"]) h2,
    body:not([data-theme="light"]) h3,
    body:not([data-theme="light"]) h4,
    body[data-theme="dark"] h1,
    body[data-theme="dark"] h2,
    body[data-theme="dark"] h3,
    body[data-theme="dark"] h4 {{
      color: #ffffff !important;
      text-shadow: 0 0 14px rgba(0, 255, 102, 0.25);
    }}

    body:not([data-theme="light"]) strong {{
      color: #ffffff;
    }}

    /* =========================================================================
       3. MENUS, TOP BARS, LETTERHEAD & COMMAND WINDOWS (GREEN-CENTERED HYPER RIMS)
       ========================================================================= */
    body:not([data-theme="light"]) .hud-bar,
    body:not([data-theme="light"]) .hud-top-bar {{
      background: linear-gradient(
        90deg,
        rgba(24, 8, 16, 0.90) 0%,
        rgba(8, 22, 14, 0.92) 50%,
        rgba(8, 16, 28, 0.90) 100%
      ) !important;
      border: 1.5px solid rgba(0, 255, 102, 0.55) !important;
      border-top: 2.5px solid transparent !important;
      border-image: var(--spectrum-green-center-rail) 1 !important;
      box-shadow: 0 8px 28px rgba(0, 0, 0, 0.72), 0 0 22px rgba(0, 255, 102, 0.22) !important;
      backdrop-filter: blur(12px) !important;
    }}

    body:not([data-theme="light"]) .vision-deck-frame {{
      background:
        radial-gradient(ellipse 60% 45% at 50% 0%, rgba(0, 255, 102, 0.20) 0%, transparent 70%),
        radial-gradient(ellipse 35% 40% at 8% 100%, rgba(255, 123, 0, 0.14) 0%, transparent 70%),
        radial-gradient(ellipse 35% 40% at 92% 100%, rgba(0, 240, 255, 0.16) 0%, transparent 70%),
        rgba(4, 12, 9, 0.90) !important;
      border: 2px solid #00ff66 !important;
      box-shadow:
        0 14px 44px rgba(0, 0, 0, 0.78),
        0 0 34px rgba(0, 255, 102, 0.28),
        -12px 0 32px rgba(255, 153, 0, 0.12),
        12px 0 32px rgba(0, 240, 255, 0.14),
        inset 0 1px 0 rgba(255, 255, 255, 0.18) !important;
      backdrop-filter: blur(14px) !important;
    }}

    body:not([data-theme="light"]) .vision-deck-frame::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 3px;
      background: var(--spectrum-green-center-rail);
      box-shadow: 0 0 14px rgba(0, 255, 102, 0.75);
      z-index: 6;
      pointer-events: none;
    }}

    /* Featured Choice Pods inside Welcoming Mind Exercise */
    body:not([data-theme="light"]) .featured-choice-pod:nth-child(1) {{
      background:
        radial-gradient(circle at 18% 12%, rgba(255, 212, 0, 0.15), transparent 55%),
        radial-gradient(circle at 85% 88%, rgba(0, 255, 102, 0.16), transparent 60%),
        rgba(5, 15, 11, 0.90) !important;
      border: 1.5px solid rgba(184, 255, 0, 0.65) !important;
      border-top: 3px solid #b8ff00 !important;
      box-shadow: 0 8px 26px rgba(0, 0, 0, 0.6), 0 0 20px rgba(184, 255, 0, 0.18) !important;
    }}

    body:not([data-theme="light"]) .featured-choice-pod:nth-child(2) {{
      background:
        radial-gradient(circle at 50% 0%, rgba(0, 255, 102, 0.18), transparent 58%),
        radial-gradient(circle at 90% 90%, rgba(0, 240, 255, 0.18), transparent 60%),
        rgba(5, 14, 18, 0.90) !important;
      border: 1.5px solid rgba(0, 240, 255, 0.65) !important;
      border-top: 3px solid #00f0ff !important;
      box-shadow: 0 8px 26px rgba(0, 0, 0, 0.6), 0 0 20px rgba(0, 240, 255, 0.20) !important;
    }}

    /* Alluring Sub-Menu Lure Toggle & Drawer */
    body:not([data-theme="light"]) .spectrum-lure-btn {{
      background:
        linear-gradient(
          90deg,
          rgba(255, 56, 92, 0.16) 0%,
          rgba(255, 170, 0, 0.14) 22%,
          rgba(0, 255, 102, 0.26) 50%,
          rgba(0, 240, 255, 0.18) 78%,
          rgba(255, 30, 196, 0.16) 100%
        ),
        rgba(4, 14, 10, 0.95) !important;
      border: 1.5px solid #00ff66 !important;
      box-shadow: 0 0 26px rgba(0, 255, 102, 0.34), inset 0 1px 0 rgba(255, 255, 255, 0.22) !important;
    }}

    body:not([data-theme="light"]) .spectrum-lure-btn:hover {{
      box-shadow: 0 8px 34px rgba(0, 255, 102, 0.52), 0 0 28px rgba(0, 240, 255, 0.35) !important;
    }}

    body:not([data-theme="light"]) .spectrum-submenu-drawer {{
      background:
        radial-gradient(ellipse 65% 40% at 50% 0%, rgba(0, 255, 102, 0.14), transparent 70%),
        rgba(4, 12, 12, 0.94) !important;
      border: 1.5px solid rgba(0, 240, 255, 0.55) !important;
      border-top: 3px solid #00ff66 !important;
      box-shadow: 0 14px 40px rgba(0, 0, 0, 0.8), 0 0 24px rgba(0, 255, 102, 0.20) !important;
    }}

    /* Main Site Command Menu & Hyperbeam Frame */
    body:not([data-theme="light"]) .menu-hyperbeam-frame {{
      background: linear-gradient(
        120deg,
        rgba(255, 56, 92, 0.45) 0%,
        rgba(255, 180, 0, 0.45) 25%,
        rgba(0, 255, 102, 0.78) 50%,
        rgba(0, 240, 255, 0.55) 75%,
        rgba(255, 30, 196, 0.45) 100%
      ) !important;
      box-shadow: 0 12px 42px rgba(0, 0, 0, 0.85), 0 0 28px rgba(0, 255, 102, 0.28) !important;
    }}

    body:not([data-theme="light"]) .menu-rail-container {{
      background:
        radial-gradient(ellipse 55% 60% at 50% 0%, rgba(0, 255, 102, 0.15), transparent 72%),
        radial-gradient(ellipse 40% 60% at 6% 100%, rgba(255, 123, 0, 0.12), transparent 70%),
        radial-gradient(ellipse 40% 60% at 94% 100%, rgba(168, 85, 255, 0.14), transparent 70%),
        rgba(5, 13, 16, 0.94) !important;
      border: 1px solid rgba(0, 255, 102, 0.45) !important;
      backdrop-filter: blur(14px) !important;
    }}

    body:not([data-theme="light"]) .menu-brand-header {{
      background: linear-gradient(
        90deg,
        rgba(255, 56, 92, 0.12) 0%,
        rgba(0, 255, 102, 0.18) 50%,
        rgba(0, 240, 255, 0.14) 100%
      ), rgba(5, 14, 18, 0.94) !important;
      border-bottom: 1.5px solid rgba(0, 255, 102, 0.45) !important;
    }}

    body:not([data-theme="light"]) .menu-pill-btn {{
      background: rgba(8, 22, 18, 0.82) !important;
      border: 1px solid rgba(0, 255, 102, 0.42) !important;
      color: #ecfff4 !important;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.12) !important;
      transition: all 0.22s ease !important;
    }}

    body:not([data-theme="light"]) .menu-pill-btn:nth-child(5n+2) {{
      border-color: rgba(0, 240, 255, 0.58) !important;
      color: #c8fbff !important;
    }}
    body:not([data-theme="light"]) .menu-pill-btn:nth-child(5n+3) {{
      border-color: rgba(255, 212, 0, 0.58) !important;
      color: #fff5bf !important;
    }}
    body:not([data-theme="light"]) .menu-pill-btn:nth-child(5n+4) {{
      border-color: rgba(168, 85, 255, 0.62) !important;
      color: #e7d1ff !important;
    }}
    body:not([data-theme="light"]) .menu-pill-btn:nth-child(5n+5) {{
      border-color: rgba(255, 107, 0, 0.62) !important;
      color: #ffd7bd !important;
    }}

    body:not([data-theme="light"]) .menu-pill-btn:hover,
    body:not([data-theme="light"]) .menu-pill-btn.active {{
      background: linear-gradient(135deg, rgba(0, 255, 102, 0.28), rgba(0, 240, 255, 0.22)) !important;
      border-color: #00ff66 !important;
      color: #ffffff !important;
      box-shadow: 0 0 18px rgba(0, 255, 102, 0.45) !important;
      transform: translateY(-2px) !important;
    }}

    /* Dropdown Flyout Windows */
    body:not([data-theme="light"]) .menu-dropdown-flyout {{
      background:
        radial-gradient(circle at 50% 0%, rgba(0, 255, 102, 0.16), transparent 65%),
        rgba(6, 15, 22, 0.97) !important;
      border: 1.5px solid #00ff66 !important;
      border-top: 3px solid #00f0ff !important;
      box-shadow: 0 14px 40px rgba(0, 0, 0, 0.88), 0 0 24px rgba(0, 255, 102, 0.30) !important;
      backdrop-filter: blur(14px) !important;
    }}

    /* Spectrum Menu Box & 12 Hyper-Bright Spectrum Nav Chips */
    body:not([data-theme="light"]) .spectrum-menubox-container {{
      background:
        radial-gradient(ellipse 55% 50% at 50% 50%, rgba(0, 255, 102, 0.16) 0%, transparent 72%),
        linear-gradient(
          90deg,
          rgba(255, 0, 85, 0.10) 0%,
          rgba(255, 123, 0, 0.09) 20%,
          rgba(0, 255, 102, 0.14) 50%,
          rgba(0, 240, 255, 0.11) 80%,
          rgba(255, 30, 196, 0.10) 100%
        ),
        rgba(4, 12, 9, 0.88) !important;
      border: 1.5px solid rgba(0, 255, 102, 0.50) !important;
      box-shadow: 0 12px 38px rgba(0, 0, 0, 0.72), 0 0 26px rgba(0, 255, 102, 0.20) !important;
      backdrop-filter: blur(12px) !important;
    }}

    body:not([data-theme="light"]) .nav-chip {{
      background-color: rgba(5, 14, 12, 0.80) !important;
      border-width: 1.5px !important;
      color: #ffffff !important;
      box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.16), 0 4px 14px rgba(0, 0, 0, 0.55) !important;
    }}

    body:not([data-theme="light"]) .chip-red     {{ border-color: #ff2a5f !important; box-shadow: 0 0 14px rgba(255, 42, 95, 0.28), inset 0 0 14px rgba(255, 42, 95, 0.14) !important; color: #ffd1dc !important; }}
    body:not([data-theme="light"]) .chip-coral   {{ border-color: #ff5722 !important; box-shadow: 0 0 14px rgba(255, 87, 34, 0.28), inset 0 0 14px rgba(255, 87, 34, 0.14) !important; color: #ffdbcf !important; }}
    body:not([data-theme="light"]) .chip-amber   {{ border-color: #ff9500 !important; box-shadow: 0 0 14px rgba(255, 149, 0, 0.28), inset 0 0 14px rgba(255, 149, 0, 0.14) !important; color: #ffe6c2 !important; }}
    body:not([data-theme="light"]) .chip-gold    {{ border-color: #ffd000 !important; box-shadow: 0 0 14px rgba(255, 208, 0, 0.28), inset 0 0 14px rgba(255, 208, 0, 0.14) !important; color: #fff4bd !important; }}
    body:not([data-theme="light"]) .chip-yellow  {{ border-color: #eeff00 !important; box-shadow: 0 0 14px rgba(238, 255, 0, 0.28), inset 0 0 14px rgba(238, 255, 0, 0.14) !important; color: #fbffc4 !important; }}
    body:not([data-theme="light"]) .chip-pear    {{ border-color: #b4ff00 !important; box-shadow: 0 0 16px rgba(180, 255, 0, 0.34), inset 0 0 16px rgba(180, 255, 0, 0.16) !important; color: #eaffbd !important; }}
    body:not([data-theme="light"]) .chip-green   {{ border-color: #00ff66 !important; border-width: 2px !important; box-shadow: 0 0 22px rgba(0, 255, 102, 0.55), inset 0 0 18px rgba(0, 255, 102, 0.24) !important; color: #ffffff !important; }}
    body:not([data-theme="light"]) .chip-mint    {{ border-color: #00ffaa !important; box-shadow: 0 0 16px rgba(0, 255, 170, 0.34), inset 0 0 16px rgba(0, 255, 170, 0.16) !important; color: #c9ffec !important; }}
    body:not([data-theme="light"]) .chip-cyan    {{ border-color: #00f0ff !important; box-shadow: 0 0 16px rgba(0, 240, 255, 0.34), inset 0 0 16px rgba(0, 240, 255, 0.16) !important; color: #ccfbff !important; }}
    body:not([data-theme="light"]) .chip-blue    {{ border-color: #2994ff !important; box-shadow: 0 0 14px rgba(41, 148, 255, 0.30), inset 0 0 14px rgba(41, 148, 255, 0.14) !important; color: #cfe6ff !important; }}
    body:not([data-theme="light"]) .chip-indigo  {{ border-color: #9b51ff !important; box-shadow: 0 0 14px rgba(155, 81, 255, 0.30), inset 0 0 14px rgba(155, 81, 255, 0.14) !important; color: #e6d4ff !important; }}
    body:not([data-theme="light"]) .chip-magenta {{ border-color: #ff26c9 !important; box-shadow: 0 0 14px rgba(255, 38, 201, 0.30), inset 0 0 14px rgba(255, 38, 201, 0.14) !important; color: #ffd1f4 !important; }}

    body:not([data-theme="light"]) .nav-chip:hover {{
      transform: translateY(-3px) scale(1.02) !important;
      color: #ffffff !important;
      filter: brightness(1.22);
    }}

    /* =========================================================================
       4. HYPER-COLOR BOX & WINDOW FLAVOR ROTATION (GREEN ANCHORED)
       Every major section, card, pod, and window pops with vibrant digital
       hyper-colors mixed out from Digital Green (#00ff66), with crisp glass
       readability.
       ========================================================================= */
    body:not([data-theme="light"]) .terminal-section {{
      position: relative;
      border-radius: 12px !important;
      padding: 26px !important;
      backdrop-filter: blur(12px) !important;
      transition: border-color 0.25s ease, box-shadow 0.25s ease !important;
    }}

    /* Terminal Sections: Cycling Hyper-Color Identities Anchored Around Digital Green */
    body:not([data-theme="light"]) .terminal-section:nth-of-type(6n+1) {{
      background:
        radial-gradient(ellipse 65% 45% at 50% 0%, rgba(0, 255, 102, 0.15), transparent 70%),
        rgba(4, 14, 10, 0.86) !important;
      border: 1.5px solid rgba(0, 255, 102, 0.55) !important;
      border-top: 3px solid #00ff66 !important;
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.72), 0 0 26px rgba(0, 255, 102, 0.18) !important;
    }}

    body:not([data-theme="light"]) .terminal-section:nth-of-type(6n+2) {{
      background:
        radial-gradient(ellipse 55% 40% at 50% 0%, rgba(0, 255, 102, 0.11), transparent 65%),
        radial-gradient(ellipse 55% 45% at 92% 10%, rgba(0, 240, 255, 0.16), transparent 68%),
        rgba(4, 13, 18, 0.87) !important;
      border: 1.5px solid rgba(0, 240, 255, 0.55) !important;
      border-top: 3px solid #00f0ff !important;
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.72), 0 0 26px rgba(0, 240, 255, 0.18) !important;
    }}

    body:not([data-theme="light"]) .terminal-section:nth-of-type(6n+3) {{
      background:
        radial-gradient(ellipse 55% 40% at 50% 0%, rgba(0, 255, 102, 0.11), transparent 65%),
        radial-gradient(ellipse 55% 45% at 10% 12%, rgba(255, 212, 0, 0.15), transparent 68%),
        rgba(12, 14, 6, 0.87) !important;
      border: 1.5px solid rgba(212, 255, 0, 0.55) !important;
      border-top: 3px solid #d4ff00 !important;
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.72), 0 0 26px rgba(212, 255, 0, 0.16) !important;
    }}

    body:not([data-theme="light"]) .terminal-section:nth-of-type(6n+4) {{
      background:
        radial-gradient(ellipse 55% 40% at 50% 0%, rgba(0, 255, 102, 0.10), transparent 65%),
        radial-gradient(ellipse 55% 45% at 88% 12%, rgba(168, 85, 255, 0.18), transparent 68%),
        rgba(10, 8, 22, 0.87) !important;
      border: 1.5px solid rgba(168, 85, 255, 0.58) !important;
      border-top: 3px solid #a855ff !important;
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.72), 0 0 26px rgba(168, 85, 255, 0.20) !important;
    }}

    body:not([data-theme="light"]) .terminal-section:nth-of-type(6n+5) {{
      background:
        radial-gradient(ellipse 55% 40% at 50% 0%, rgba(0, 255, 102, 0.10), transparent 65%),
        radial-gradient(ellipse 55% 45% at 10% 12%, rgba(255, 123, 0, 0.17), transparent 68%),
        rgba(18, 10, 8, 0.87) !important;
      border: 1.5px solid rgba(255, 123, 0, 0.58) !important;
      border-top: 3px solid #ff7b00 !important;
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.72), 0 0 26px rgba(255, 123, 0, 0.18) !important;
    }}

    body:not([data-theme="light"]) .terminal-section:nth-of-type(6n+6) {{
      background:
        radial-gradient(ellipse 55% 40% at 50% 0%, rgba(0, 255, 102, 0.11), transparent 65%),
        radial-gradient(ellipse 55% 45% at 88% 12%, rgba(255, 30, 196, 0.17), transparent 68%),
        rgba(16, 7, 18, 0.87) !important;
      border: 1.5px solid rgba(255, 30, 196, 0.56) !important;
      border-top: 3px solid #ff1ec4 !important;
      box-shadow: 0 12px 34px rgba(0, 0, 0, 0.72), 0 0 26px rgba(255, 30, 196, 0.18) !important;
    }}

    /* Cards, Feature Boxes, Sub-Dock Cards, Pillar Cards, Diary Cards, Game Panels */
    body:not([data-theme="light"]) .cyber-card,
    body:not([data-theme="light"]) .tech-feature-box,
    body:not([data-theme="light"]) .sub-dock-card,
    body:not([data-theme="light"]) .public-proj-card,
    body:not([data-theme="light"]) .pillar-monolith-card,
    body:not([data-theme="light"]) .diary-entry-card,
    body:not([data-theme="light"]) .gauge-card,
    body:not([data-theme="light"]) .mono-panel-box,
    body:not([data-theme="light"]) .balance-card,
    body:not([data-theme="light"]) .creator-card,
    body:not([data-theme="light"]) .creator-persona-card,
    body:not([data-theme="light"]) .github-ecosystem-box,
    body:not([data-theme="light"]) .vision-module,
    body:not([data-theme="light"]) .wsm-calculator-box,
    body:not([data-theme="light"]) .spectrum-legend-card {{
      backdrop-filter: blur(10px) !important;
      border-radius: 10px !important;
      transition: transform 0.22s ease, border-color 0.22s ease, box-shadow 0.22s ease !important;
    }}

    /* Hyper-Color Box Cycle: 1 = Digital Green Core */
    body:not([data-theme="light"]) .cyber-card:nth-child(6n+1),
    body:not([data-theme="light"]) .tech-feature-box:nth-child(6n+1),
    body:not([data-theme="light"]) .sub-dock-card:nth-child(6n+1),
    body:not([data-theme="light"]) .public-proj-card:nth-child(6n+1),
    body:not([data-theme="light"]) .pillar-monolith-card:nth-child(6n+1),
    body:not([data-theme="light"]) .diary-entry-card:nth-child(6n+1),
    body:not([data-theme="light"]) .gauge-card:nth-child(6n+1),
    body:not([data-theme="light"]) .balance-card:nth-child(6n+1),
    body:not([data-theme="light"]) .vision-module:nth-child(6n+1) {{
      background:
        radial-gradient(circle at 50% 0%, rgba(0, 255, 102, 0.20), transparent 64%),
        rgba(4, 15, 10, 0.88) !important;
      border: 1.5px solid rgba(0, 255, 102, 0.65) !important;
      border-top: 3px solid #00ff66 !important;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.62), 0 0 20px rgba(0, 255, 102, 0.20), inset 0 1px 0 rgba(255, 255, 255, 0.14) !important;
    }}

    /* Hyper-Color Box Cycle: 2 = Electric Cyan-Mint (Green -> Cyan) */
    body:not([data-theme="light"]) .cyber-card:nth-child(6n+2),
    body:not([data-theme="light"]) .tech-feature-box:nth-child(6n+2),
    body:not([data-theme="light"]) .sub-dock-card:nth-child(6n+2),
    body:not([data-theme="light"]) .public-proj-card:nth-child(6n+2),
    body:not([data-theme="light"]) .pillar-monolith-card:nth-child(6n+2),
    body:not([data-theme="light"]) .diary-entry-card:nth-child(6n+2),
    body:not([data-theme="light"]) .gauge-card:nth-child(6n+2),
    body:not([data-theme="light"]) .balance-card:nth-child(6n+2),
    body:not([data-theme="light"]) .vision-module:nth-child(6n+2) {{
      background:
        radial-gradient(circle at 20% 0%, rgba(0, 255, 102, 0.14), transparent 55%),
        radial-gradient(circle at 85% 0%, rgba(0, 240, 255, 0.22), transparent 62%),
        rgba(4, 14, 20, 0.88) !important;
      border: 1.5px solid rgba(0, 240, 255, 0.68) !important;
      border-top: 3px solid #00f0ff !important;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.62), 0 0 20px rgba(0, 240, 255, 0.22), inset 0 1px 0 rgba(255, 255, 255, 0.14) !important;
    }}

    /* Hyper-Color Box Cycle: 3 = Volt Lime-Gold (Green -> Pear/Gold) */
    body:not([data-theme="light"]) .cyber-card:nth-child(6n+3),
    body:not([data-theme="light"]) .tech-feature-box:nth-child(6n+3),
    body:not([data-theme="light"]) .sub-dock-card:nth-child(6n+3),
    body:not([data-theme="light"]) .public-proj-card:nth-child(6n+3),
    body:not([data-theme="light"]) .pillar-monolith-card:nth-child(6n+3),
    body:not([data-theme="light"]) .diary-entry-card:nth-child(6n+3),
    body:not([data-theme="light"]) .gauge-card:nth-child(6n+3),
    body:not([data-theme="light"]) .balance-card:nth-child(6n+3),
    body:not([data-theme="light"]) .vision-module:nth-child(6n+3) {{
      background:
        radial-gradient(circle at 80% 0%, rgba(0, 255, 102, 0.14), transparent 55%),
        radial-gradient(circle at 18% 0%, rgba(255, 212, 0, 0.21), transparent 62%),
        rgba(12, 16, 6, 0.88) !important;
      border: 1.5px solid rgba(212, 255, 0, 0.68) !important;
      border-top: 3px solid #d4ff00 !important;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.62), 0 0 20px rgba(212, 255, 0, 0.20), inset 0 1px 0 rgba(255, 255, 255, 0.14) !important;
    }}

    /* Hyper-Color Box Cycle: 4 = Ultraviolet Electric Violet (Green -> Violet) */
    body:not([data-theme="light"]) .cyber-card:nth-child(6n+4),
    body:not([data-theme="light"]) .tech-feature-box:nth-child(6n+4),
    body:not([data-theme="light"]) .sub-dock-card:nth-child(6n+4),
    body:not([data-theme="light"]) .public-proj-card:nth-child(6n+4),
    body:not([data-theme="light"]) .pillar-monolith-card:nth-child(6n+4),
    body:not([data-theme="light"]) .diary-entry-card:nth-child(6n+4),
    body:not([data-theme="light"]) .gauge-card:nth-child(6n+4),
    body:not([data-theme="light"]) .balance-card:nth-child(6n+4),
    body:not([data-theme="light"]) .vision-module:nth-child(6n+4) {{
      background:
        radial-gradient(circle at 20% 0%, rgba(0, 255, 102, 0.13), transparent 55%),
        radial-gradient(circle at 85% 0%, rgba(168, 85, 255, 0.24), transparent 62%),
        rgba(11, 8, 22, 0.88) !important;
      border: 1.5px solid rgba(168, 85, 255, 0.72) !important;
      border-top: 3px solid #a855ff !important;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.62), 0 0 22px rgba(168, 85, 255, 0.24), inset 0 1px 0 rgba(255, 255, 255, 0.14) !important;
    }}

    /* Hyper-Color Box Cycle: 5 = Solar Coral-Amber (Green -> Amber/Coral) */
    body:not([data-theme="light"]) .cyber-card:nth-child(6n+5),
    body:not([data-theme="light"]) .tech-feature-box:nth-child(6n+5),
    body:not([data-theme="light"]) .sub-dock-card:nth-child(6n+5),
    body:not([data-theme="light"]) .public-proj-card:nth-child(6n+5),
    body:not([data-theme="light"]) .pillar-monolith-card:nth-child(6n+5),
    body:not([data-theme="light"]) .diary-entry-card:nth-child(6n+5),
    body:not([data-theme="light"]) .gauge-card:nth-child(6n+5),
    body:not([data-theme="light"]) .balance-card:nth-child(6n+5),
    body:not([data-theme="light"]) .vision-module:nth-child(6n+5) {{
      background:
        radial-gradient(circle at 80% 0%, rgba(0, 255, 102, 0.13), transparent 55%),
        radial-gradient(circle at 18% 0%, rgba(255, 123, 0, 0.24), transparent 62%),
        rgba(18, 10, 8, 0.88) !important;
      border: 1.5px solid rgba(255, 123, 0, 0.72) !important;
      border-top: 3px solid #ff7b00 !important;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.62), 0 0 22px rgba(255, 123, 0, 0.22), inset 0 1px 0 rgba(255, 255, 255, 0.14) !important;
    }}

    /* Hyper-Color Box Cycle: 6 = Hyper Magenta-Plasma (Green -> Magenta) */
    body:not([data-theme="light"]) .cyber-card:nth-child(6n+6),
    body:not([data-theme="light"]) .tech-feature-box:nth-child(6n+6),
    body:not([data-theme="light"]) .sub-dock-card:nth-child(6n+6),
    body:not([data-theme="light"]) .public-proj-card:nth-child(6n+6),
    body:not([data-theme="light"]) .pillar-monolith-card:nth-child(6n+6),
    body:not([data-theme="light"]) .diary-entry-card:nth-child(6n+6),
    body:not([data-theme="light"]) .gauge-card:nth-child(6n+6),
    body:not([data-theme="light"]) .balance-card:nth-child(6n+6),
    body:not([data-theme="light"]) .vision-module:nth-child(6n+6) {{
      background:
        radial-gradient(circle at 20% 0%, rgba(0, 255, 102, 0.13), transparent 55%),
        radial-gradient(circle at 85% 0%, rgba(255, 30, 196, 0.24), transparent 62%),
        rgba(18, 7, 19, 0.88) !important;
      border: 1.5px solid rgba(255, 30, 196, 0.72) !important;
      border-top: 3px solid #ff1ec4 !important;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.62), 0 0 22px rgba(255, 30, 196, 0.24), inset 0 1px 0 rgba(255, 255, 255, 0.14) !important;
    }}

    /* Hover Elevation & Luminous Pop on All Boxes */
    body:not([data-theme="light"]) .cyber-card:hover,
    body:not([data-theme="light"]) .tech-feature-box:hover,
    body:not([data-theme="light"]) .sub-dock-card:hover,
    body:not([data-theme="light"]) .public-proj-card:hover,
    body:not([data-theme="light"]) .pillar-monolith-card:hover,
    body:not([data-theme="light"]) .diary-entry-card:hover,
    body:not([data-theme="light"]) .gauge-card:hover,
    body:not([data-theme="light"]) .balance-card:hover {{
      transform: translateY(-3px) !important;
      filter: brightness(1.08);
      box-shadow: 0 14px 34px rgba(0, 0, 0, 0.78), 0 0 28px rgba(0, 255, 102, 0.32) !important;
    }}

    /* Showcase Windows: Shadertoy, Monopoly, Billboard, Manifesto, GitHub, Audio HUD */
    body:not([data-theme="light"]) .shadertoy-tribute-frame,
    body:not([data-theme="light"]) .monopoly-frame,
    body:not([data-theme="light"]) .billboard-hot-box {{
      background:
        radial-gradient(ellipse 55% 40% at 50% 0%, rgba(0, 255, 102, 0.18), transparent 68%),
        radial-gradient(ellipse 35% 45% at 6% 90%, rgba(255, 123, 0, 0.14), transparent 70%),
        radial-gradient(ellipse 35% 45% at 94% 90%, rgba(0, 240, 255, 0.16), transparent 70%),
        rgba(4, 12, 10, 0.90) !important;
      border: 2px solid #00ff66 !important;
      box-shadow:
        0 16px 48px rgba(0, 0, 0, 0.80),
        0 0 38px rgba(0, 255, 102, 0.25),
        inset 0 1px 0 rgba(255, 255, 255, 0.18) !important;
    }}

    body:not([data-theme="light"]) .github-ecosystem-box {{
      background:
        radial-gradient(circle at 12% 0%, rgba(0, 255, 102, 0.16), transparent 55%),
        radial-gradient(circle at 88% 100%, rgba(0, 240, 255, 0.16), transparent 60%),
        rgba(5, 14, 16, 0.88) !important;
      border: 1.5px solid rgba(0, 240, 255, 0.55) !important;
      border-top: 3px solid #00ff66 !important;
      box-shadow: 0 10px 28px rgba(0, 0, 0, 0.65), 0 0 20px rgba(0, 255, 102, 0.16) !important;
    }}

    body:not([data-theme="light"]) .audio-mini-pill {{
      background:
        linear-gradient(
          90deg,
          rgba(255, 123, 0, 0.18) 0%,
          rgba(0, 255, 102, 0.28) 50%,
          rgba(0, 240, 255, 0.20) 100%
        ),
        rgba(3, 14, 9, 0.92) !important;
      border: 1.5px solid #00ff66 !important;
      box-shadow: 0 10px 30px rgba(0, 0, 0, 0.82), 0 0 22px rgba(0, 255, 102, 0.38) !important;
    }}

    body:not([data-theme="light"]) .audio-expanded-panel {{
      background:
        radial-gradient(ellipse 65% 38% at 50% 0%, rgba(0, 255, 102, 0.18), transparent 70%),
        radial-gradient(ellipse 40% 45% at 95% 100%, rgba(0, 240, 255, 0.14), transparent 70%),
        rgba(3, 12, 10, 0.96) !important;
      border: 2px solid #00ff66 !important;
      box-shadow: 0 16px 46px rgba(0, 0, 0, 0.90), 0 0 34px rgba(0, 255, 102, 0.35) !important;
    }}

    /* =========================================================================
       5. LIGHT MODE HYPER-COLOR BOX FLAVOR (BRIGHT, CLEAN & ULTRA-READABLE)
       ========================================================================= */
    body[data-theme="light"] .vision-deck-frame {{
      background:
        radial-gradient(ellipse 60% 45% at 50% 0%, rgba(0, 230, 102, 0.12), transparent 68%),
        rgba(255, 255, 255, 0.94) !important;
      border: 2px solid #00a844 !important;
      box-shadow: 0 10px 32px rgba(0, 110, 48, 0.14) !important;
    }}

    body[data-theme="light"] .terminal-section {{
      background: rgba(255, 255, 255, 0.92) !important;
      backdrop-filter: blur(10px) !important;
      border-radius: 12px !important;
      padding: 26px !important;
    }}

    body[data-theme="light"] .terminal-section:nth-of-type(6n+1) {{ border: 1.5px solid #00b84d !important; border-top: 3.5px solid #00c853 !important; box-shadow: 0 8px 24px rgba(0, 160, 68, 0.12) !important; }}
    body[data-theme="light"] .terminal-section:nth-of-type(6n+2) {{ border: 1.5px solid #00a8cc !important; border-top: 3.5px solid #00b8e6 !important; box-shadow: 0 8px 24px rgba(0, 168, 204, 0.12) !important; }}
    body[data-theme="light"] .terminal-section:nth-of-type(6n+3) {{ border: 1.5px solid #b5a800 !important; border-top: 3.5px solid #d4c400 !important; box-shadow: 0 8px 24px rgba(180, 168, 0, 0.12) !important; }}
    body[data-theme="light"] .terminal-section:nth-of-type(6n+4) {{ border: 1.5px solid #8a3ffc !important; border-top: 3.5px solid #9b51ff !important; box-shadow: 0 8px 24px rgba(138, 63, 252, 0.12) !important; }}
    body[data-theme="light"] .terminal-section:nth-of-type(6n+5) {{ border: 1.5px solid #e66a00 !important; border-top: 3.5px solid #ff7b00 !important; box-shadow: 0 8px 24px rgba(230, 106, 0, 0.12) !important; }}
    body[data-theme="light"] .terminal-section:nth-of-type(6n+6) {{ border: 1.5px solid #d9149e !important; border-top: 3.5px solid #f01eb4 !important; box-shadow: 0 8px 24px rgba(217, 20, 158, 0.12) !important; }}

    body[data-theme="light"] .cyber-card:nth-child(6n+1),
    body[data-theme="light"] .tech-feature-box:nth-child(6n+1),
    body[data-theme="light"] .sub-dock-card:nth-child(6n+1),
    body[data-theme="light"] .public-proj-card:nth-child(6n+1),
    body[data-theme="light"] .pillar-monolith-card:nth-child(6n+1),
    body[data-theme="light"] .diary-entry-card:nth-child(6n+1) {{ background: rgba(242, 255, 247, 0.94) !important; border: 1.5px solid #00b84d !important; border-top: 3px solid #00c853 !important; }}

    body[data-theme="light"] .cyber-card:nth-child(6n+2),
    body[data-theme="light"] .tech-feature-box:nth-child(6n+2),
    body[data-theme="light"] .sub-dock-card:nth-child(6n+2),
    body[data-theme="light"] .public-proj-card:nth-child(6n+2),
    body[data-theme="light"] .pillar-monolith-card:nth-child(6n+2),
    body[data-theme="light"] .diary-entry-card:nth-child(6n+2) {{ background: rgba(240, 252, 255, 0.94) !important; border: 1.5px solid #00a8cc !important; border-top: 3px solid #00b8e6 !important; }}

    body[data-theme="light"] .cyber-card:nth-child(6n+3),
    body[data-theme="light"] .tech-feature-box:nth-child(6n+3),
    body[data-theme="light"] .sub-dock-card:nth-child(6n+3),
    body[data-theme="light"] .public-proj-card:nth-child(6n+3),
    body[data-theme="light"] .pillar-monolith-card:nth-child(6n+3),
    body[data-theme="light"] .diary-entry-card:nth-child(6n+3) {{ background: rgba(254, 255, 240, 0.94) !important; border: 1.5px solid #b8ab00 !important; border-top: 3px solid #d4c400 !important; }}

    body[data-theme="light"] .cyber-card:nth-child(6n+4),
    body[data-theme="light"] .tech-feature-box:nth-child(6n+4),
    body[data-theme="light"] .sub-dock-card:nth-child(6n+4),
    body[data-theme="light"] .public-proj-card:nth-child(6n+4),
    body[data-theme="light"] .pillar-monolith-card:nth-child(6n+4),
    body[data-theme="light"] .diary-entry-card:nth-child(6n+4) {{ background: rgba(248, 242, 255, 0.94) !important; border: 1.5px solid #8a3ffc !important; border-top: 3px solid #9b51ff !important; }}

    body[data-theme="light"] .cyber-card:nth-child(6n+5),
    body[data-theme="light"] .tech-feature-box:nth-child(6n+5),
    body[data-theme="light"] .sub-dock-card:nth-child(6n+5),
    body[data-theme="light"] .public-proj-card:nth-child(6n+5),
    body[data-theme="light"] .pillar-monolith-card:nth-child(6n+5),
    body[data-theme="light"] .diary-entry-card:nth-child(6n+5) {{ background: rgba(255, 247, 240, 0.94) !important; border: 1.5px solid #e66a00 !important; border-top: 3px solid #ff7b00 !important; }}

    body[data-theme="light"] .cyber-card:nth-child(6n+6),
    body[data-theme="light"] .tech-feature-box:nth-child(6n+6),
    body[data-theme="light"] .sub-dock-card:nth-child(6n+6),
    body[data-theme="light"] .public-proj-card:nth-child(6n+6),
    body[data-theme="light"] .pillar-monolith-card:nth-child(6n+6),
    body[data-theme="light"] .diary-entry-card:nth-child(6n+6) {{ background: rgba(255, 242, 252, 0.94) !important; border: 1.5px solid #d9149e !important; border-top: 3px solid #f01eb4 !important; }}

    /* Light Mode Contrast Polish: Scanlines, Billboard, Oscillator Dock & Uplink Button */
    body[data-theme="light"] .vision-deck-scanlines {{
      display: none !important;
    }}

    body[data-theme="light"] .vision-divine-callout,
    body[data-theme="light"] .vision-divine-callout .manifesto-core {{
      color: #045526 !important;
      text-shadow: none !important;
      font-weight: 800 !important;
    }}

    body[data-theme="light"] .welcoming-mind-pill {{
      background: rgba(0, 184, 77, 0.12) !important;
      border-color: #009940 !important;
    }}

    body[data-theme="light"] .mind-pill-text {{
      color: #035c28 !important;
      text-shadow: none !important;
    }}

    body[data-theme="light"] .welcoming-mind-desc {{
      color: #082414 !important;
    }}

    body[data-theme="light"] .billboard-hot-box {{
      background: rgba(255, 255, 255, 0.95) !important;
      border: 2px solid #00a844 !important;
      box-shadow: 0 10px 30px rgba(0, 120, 50, 0.14) !important;
    }}

    body[data-theme="light"] .billboard-hot-box .billboard-spectrum-backplane {{
      opacity: 0.35 !important;
    }}

    body[data-theme="light"] .chip-card {{
      background: rgba(248, 253, 250, 0.96) !important;
      border: 1.5px solid #00a844 !important;
      color: #061c10 !important;
    }}

    body[data-theme="light"] .diary-spectrum-dock,
    body[data-theme="light"] .diary-blackbox-track {{
      background: rgba(244, 252, 247, 0.96) !important;
      border-color: #009940 !important;
      color: #052010 !important;
      box-shadow: 0 4px 14px rgba(0, 100, 40, 0.10) !important;
    }}

    body[data-theme="light"] .uplink-submit-button,
    body[data-theme="light"] .uplink-submit-button .btn-text,
    body[data-theme="light"] .uplink-submit-button .btn-glyph {{
      background: #008a38 !important;
      border-color: #006b2b !important;
      color: #ffffff !important;
    }}
{END_MARKER}
'''

def apply_to_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # If already injected, replace cleanly
    if START_MARKER in content and END_MARKER in content:
        pat = re.compile(re.escape(START_MARKER) + r'[\s\S]*?' + re.escape(END_MARKER))
        content = pat.sub(HYPER_SPECTRUM_CSS.strip(), content, count=1)
        print(f'Updated existing Green-Centered Hyper-Spectrum theme block in {os.path.basename(path)}.')
    else:
        # Insert right before the closing </style> of the MAIN stylesheet (largest <style> block)
        matches = list(re.finditer(r'<style[^>]*>[\s\S]*?</style>', content))
        if not matches:
            print(f'ERROR: No <style> block found in {path}')
            return False
        main_style = max(matches, key=lambda m: len(m.group(0)))
        close_idx = main_style.end() - len('</style>')
        content = content[:close_idx] + HYPER_SPECTRUM_CSS + '\n</style>' + content[main_style.end():]
        print(f'Injected Green-Centered Hyper-Spectrum theme block into {os.path.basename(path)} (len={len(main_style.group(0))}).')

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    return True

def main():
    ok = apply_to_file(HOMEPAGE_PATH)
    archetypes_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'archetypes.html')
    if os.path.exists(archetypes_path):
        ok = apply_to_file(archetypes_path) and ok
    return 0 if ok else 1

if __name__ == '__main__':
    raise SystemExit(main())
