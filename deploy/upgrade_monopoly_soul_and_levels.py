"""
Upgrade Part 2:
Comprehensive overhaul of all non-Shadertoy games + Bonus Studio enhancements:
1. Spectrum Monopoly Simulator (#spectrum-monopoly) - full gameplay mechanics, clickable tile inspector,
   working Acquire/Finance/Upgrade Deed, 16 unique Moral Crossroads, live Education & Spiritual Anchor,
   interactive 3D sphere drag rotation, and shared LumbrosGameBus.
2. Dual-Screen Digital Human Life Simulator & Entire Soul Calculator (#soul-simulator-experience) -
   breathing holographic avatar, clickable 7 Chakras, live scrolling ECG monitor, 16 scenarios (4 per persona),
   Relationship Trust Network meters, Outcome Delta cards, dynamic pillar sub-metrics, 4-Axis Radar canvas,
   and fixed Sight Prescription sync.
3. Real-World Tech Levels 01-04 (#real-world-levels-experience) -
   Level 01 Bank paycheck cycles + custom transfers/debt paydown + statement ledger;
   Level 02 Local Brand Grocery Store with 5 authentic store-specific weekly flyers (30 unique deals),
   category filters, weekly budget progress bar, +/-/remove cart controls, printable digital receipt;
   Level 03 Interactive Household Bills & Rx Optimizer dynamically lowering monthly burn & expanding Bank Runway;
   Level 04 Real dynamic Master Freedom Score + claimable Monopoly Sovereign Bonus.
4. Bonus Shadertoy Studio (#shadertoy-bonus-studio) - working Scroll-to-Warp (wheel) + custom picture wrap.

STRICT WORDPRESS SAFETY RULE: ZERO raw '&&' inside any <script> block.
"""

import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HOMEPAGE_PATH = os.path.join(BASE_DIR, 'homepage.html')

with open(HOMEPAGE_PATH, 'r', encoding='utf-8') as f:
    home = f.read()

print(f"Loaded homepage.html ({len(home)} chars)")

# ---------------------------------------------------------------------------
# 1. Upgrade Monopoly Location/Action/Inspector + Dual-Screen + Real-World Levels HTML
# ---------------------------------------------------------------------------
NEW_MONOPOLY_LOWER_HTML = '''<!-- Current Location Badge & Live Dice Readout -->
            <div class="current-tile-display" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
              <div>
                <span class="cur-tile-label">CURRENT LOCATION:</span>
                <span class="cur-tile-name" id="mono-current-tile-name">TILE 03: WORKING-CLASS SUBURB</span>
              </div>
              <div style="display:flex; align-items:center; gap:10px; flex-wrap:wrap;">
                <span id="mono-deeds-badge" style="font-family:'Share Tech Mono',monospace; font-size:0.74rem; color:#00e5ff; background:rgba(0,229,255,0.12); border:1px solid rgba(0,229,255,0.35); padding:4px 10px; border-radius:4px;">
                  DEEDS OWNED: 0 / 9
                </span>
                <span class="mono-dice-pill" id="mono-dice-pill">🎲 READY TO ROLL</span>
              </div>
            </div>

            <!-- Interactive Tile Inspector Panel (Click any of the 12 Tiles above!) -->
            <div class="mono-tile-inspector" id="mono-tile-inspector" style="background:rgba(4,16,28,0.88); border:1px solid rgba(0,229,255,0.35); border-radius:6px; padding:10px 14px; margin:10px 0 14px 0; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
              <div>
                <div style="font-size:0.66rem; color:#00e5ff; font-family:'Share Tech Mono',monospace; letter-spacing:1px;">
                  SELECTED STRATUM INSPECTOR (CLICK ANY TILE ON BOARD TO INSPECT)
                </div>
                <div id="mono-inspect-title" style="color:#ffffff; font-weight:800; font-size:0.86rem; margin-top:2px;">
                  03. WORKING-CLASS SUBURB // 600nm AMBER STRATUM
                </div>
                <div id="mono-inspect-stats" style="font-size:0.72rem; color:#8ce4a7; margin-top:2px;">
                  Price: $240,000 &bull; 10% Mortgage Down: $24,000 &bull; 5% Co-Op Entry: $12,000 &bull; Yield: +$1,800/mo
                </div>
              </div>
              <div style="display:flex; gap:6px; flex-wrap:wrap;">
                <button type="button" id="btn-mono-coop-buy" style="background:rgba(0,229,255,0.15); border:1px solid #00e5ff; color:#00e5ff; font-size:0.7rem; font-weight:800; padding:6px 10px; border-radius:4px; cursor:pointer;">
                  🤝 CO-OP SHARE (5% ENTRY)
                </button>
                <button type="button" id="btn-mono-upgrade-deed" style="background:rgba(0,255,102,0.15); border:1px solid #00ff66; color:#00ff66; font-size:0.7rem; font-weight:800; padding:6px 10px; border-radius:4px; cursor:pointer; display:none;">
                  ⬆️ UPGRADE TO 532nm ECO-TRUST
                </button>
              </div>
            </div>

            <!-- Interactive Decision & Turn Rail -->
            <div class="mono-action-console">
              <button type="button" class="action-btn roll-btn" id="btn-mono-roll">
                <span>🎲 ADVANCE LIFE &amp; ROLL (1-6)</span>
              </button>
              <button type="button" class="action-btn buy-btn" id="btn-mono-buy">
                <span>🏢 ACQUIRE / FINANCE DEED</span>
              </button>
              <button type="button" class="action-btn moral-btn" id="btn-mono-moral-choice">
                <span>⚖️ DRAW MORAL CROSSROADS</span>
              </button>
              <button type="button" class="action-btn rest-btn" id="btn-mono-restitution">
                <span>🕊️ RESTITUTION TO GREEN COMMONS</span>
              </button>
            </div>

            <!-- Endgame / Planetary Status Alert Banner -->
            <div id="mono-status-banner" style="display:none; margin:12px 0; padding:12px 16px; border-radius:6px; border:1px solid #00ff66; background:rgba(0,255,102,0.14); justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
              <div>
                <div id="mono-status-title" style="color:#00ff66; font-weight:900; font-size:0.9rem;">🏆 532nm PLANETARY EQUILIBRIUM ACHIEVED!</div>
                <div id="mono-status-desc" style="color:#ffffff; font-size:0.74rem; margin-top:2px;">You balanced financial sovereignty with ecological and human flourishing.</div>
              </div>
              <button type="button" id="btn-mono-new-cycle" style="background:#00ff66; color:#02070f; border:none; font-size:0.72rem; font-weight:900; padding:6px 12px; border-radius:4px; cursor:pointer;">
                ↺ START FRESH DESTINY
              </button>
            </div>

            <!-- Event Dialogue & Stacking Choices Drawer -->
            <div class="mono-event-dialogue" id="mono-event-box">
              <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:6px; margin-bottom:4px;">
                <div class="event-headline" id="event-headline" style="margin:0;">LIFE EVENT // YEAR 1: WORKING-CLASS SUBURB</div>
                <span id="mono-event-state-tag" style="font-family:'Share Tech Mono',monospace; font-size:0.66rem; color:#00ff66; background:rgba(0,255,102,0.12); border:1px solid rgba(0,255,102,0.3); padding:2px 7px; border-radius:3px;">DECISION ACTIVE</span>
              </div>
              <p class="event-body" id="event-body">
                You work in the industrial district. A local multifamily apartment building in Tile 03 is up for auction. 
                Will you partner with neighborhood families to form a cooperative land trust (Honorable), or take out an aggressive private loan to evict current tenants and double rents?
              </p>
              <div id="mono-choice-outcome-bar" style="display:none; margin-bottom:10px; padding:8px 10px; background:rgba(0,0,0,0.45); border-left:3px solid #00ff66; border-radius:0 4px 4px 0; font-size:0.73rem; color:#d0f8df;"></div>
              <div class="event-choices-row" id="event-choices-row">
                <button type="button" class="choice-btn honorable" id="btn-choice-honorable">
                  <span id="choice-honorable-label">✔ CHOICE A: COOPERATIVE LAND TRUST (+$220/mo, +8 Karma, +3% Humanity)</span>
                </button>
                <button type="button" class="choice-btn shadow" id="btn-choice-shadow">
                  <span id="choice-shadow-label">⚠️ CHOICE B: PREDATORY SHELL FLIP (+$38K Cash, -16 Karma, -6% Humanity)</span>
                </button>
              </div>
            </div>

            <!-- Story Log Stream -->
            <div class="mono-story-log">
              <div class="log-title">TRANSMISSION FEED &amp; STACKING CHOICES LOG:</div>
              <div class="log-entries" id="mono-log-entries">
                <div class="log-entry">⟦ SYSTEM ⟧ Character initialized as Working Class Hustler in Tile 03. AI Pro Tier active ($20/mo).</div>
                <div class="log-entry">⟦ MACRO ⟧ Environment at 82%, Human Index at 76%. Balance held at Green Commons.</div>
              </div>
            </div>

          </div>
        </div>

      </div>
      <!-- =========================================================================
           PART 2: DUAL-SCREEN DIGITAL HUMAN LIFE SIMULATOR & THE ENTIRE SOUL CALCULATOR
           POWERED BY NEURAL AI CO-PILOT // FROM SINGLE WOMAN TO WORKING MOTHER, MARRIED & NETWORKS
           ========================================================================= -->
      <div class="soul-simulator-wrapper" id="soul-simulator-experience" style="margin-top: 40px; border-top: 2px solid rgba(0,255,102,0.3); padding-top: 30px;">
        
        <div style="text-align: center; margin-bottom: 25px;">
          <div style="display: inline-block; background: rgba(0,255,102,0.12); border: 1px solid #00ff66; padding: 4px 14px; border-radius: 4px; font-size: 0.75rem; font-weight: 800; color: #00ff66; letter-spacing: 2px; margin-bottom: 8px;">
            ⟬ DUAL-SCREEN INTERACTIVE SIMULATOR // 16 LIFE CHAPTERS ⟭
          </div>
          <h3 style="color: #ffffff; font-size: 1.35rem; font-weight: 800; margin: 0 0 8px 0; letter-spacing: 1px;">
            DIGITAL HUMAN LIFE CHOICES &amp; THE ENTIRE SOUL CALCULATOR
          </h3>
          <p style="color: #8ce4a7; font-size: 0.8rem; max-width: 860px; margin: 0 auto; line-height: 1.5;">
            Step into the dual-screen cockpit. On <strong>Screen A</strong>, click any of the <strong>7 glowing chakras</strong> on the breathing digital human, track live ECG coherence, and navigate 4-chapter daily life arcs across single independence, working motherhood, marriage, and social networks. On <strong>Screen B</strong>, <strong>The Entire Soul Calculator</strong> updates live Mind, Body, Soul, Life Capital, and 4-Axis Radar geometry in real time.
          </p>
        </div>

        <!-- Dual-Screen Cockpit Grid -->
        <div class="dual-screen-cockpit-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 24px; margin-bottom: 35px;">
          
          <!-- SCREEN A: DIGITAL HUMAN BIOMETRIC ANIMATION & DAILY LIFE CHOICES -->
          <div class="cockpit-screen screen-left" style="background: rgba(4,14,24,0.85); border: 1px solid rgba(0,255,102,0.35); border-radius: 8px; padding: 20px; box-shadow: 0 0 25px rgba(0,255,102,0.08); display: flex; flex-direction: column;">
            
            <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0,255,102,0.25); padding-bottom: 12px; margin-bottom: 15px;">
              <div>
                <span style="background: #00e5ff; color: #030a12; font-weight: 900; font-size: 0.7rem; padding: 2px 7px; border-radius: 3px;">SCREEN A</span>
                <span style="color: #ffffff; font-weight: 800; font-size: 0.95rem; margin-left: 8px; letter-spacing: 1px;">DIGITAL HUMAN LIFE SIMULATOR</span>
              </div>
              <div style="font-size: 0.7rem; color: #00ff66; font-family: 'Share Tech Mono', monospace;">
                AI CO-PILOT: <span style="color: #00e5ff; font-weight: 800;">NEURAL SYNC</span>
              </div>
            </div>

            <!-- Persona Selector Tabs -->
            <div style="margin-bottom: 14px;">
              <div style="font-size: 0.72rem; color: #8ce4a7; margin-bottom: 6px; font-weight: 700; letter-spacing: 1px;">
                SELECT HUMAN ARCHETYPE &amp; LIFE PHASE (4 CHAPTERS EACH):
              </div>
              <div class="persona-tab-group" style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 6px;">
                <button type="button" class="persona-btn active" data-persona="single_woman" style="background: rgba(0,255,102,0.15); border: 1px solid #00ff66; color: #ffffff; padding: 7px 10px; font-size: 0.72rem; font-weight: 700; border-radius: 4px; cursor: pointer; text-align: left; transition: all 0.2s ease;">
                  👩 SINGLE WOMAN // CAREER &amp; INDEPENDENCE
                </button>
                <button type="button" class="persona-btn" data-persona="working_mother" style="background: rgba(5,15,25,0.7); border: 1px solid rgba(0,229,255,0.3); color: #8ce4a7; padding: 7px 10px; font-size: 0.72rem; font-weight: 700; border-radius: 4px; cursor: pointer; text-align: left; transition: all 0.2s ease;">
                  🤱 WORKING MOTHER // FAMILY PILLAR
                </button>
                <button type="button" class="persona-btn" data-persona="married" style="background: rgba(5,15,25,0.7); border: 1px solid rgba(0,229,255,0.3); color: #8ce4a7; padding: 7px 10px; font-size: 0.72rem; font-weight: 700; border-radius: 4px; cursor: pointer; text-align: left; transition: all 0.2s ease;">
                  💍 MARRIED // JOINT PARTNERSHIP
                </button>
                <button type="button" class="persona-btn" data-persona="networks" style="background: rgba(5,15,25,0.7); border: 1px solid rgba(0,229,255,0.3); color: #8ce4a7; padding: 7px 10px; font-size: 0.72rem; font-weight: 700; border-radius: 4px; cursor: pointer; text-align: left; transition: all 0.2s ease;">
                  🌐 SOCIAL NETWORKS &amp; CASUAL TIES
                </button>
              </div>
            </div>

            <!-- Digital Human Biometric Avatar Canvas Frame -->
            <div style="position: relative; width: 100%; height: 270px; background: #01060c; border: 1px solid rgba(0,255,102,0.25); border-radius: 6px; overflow: hidden; margin-bottom: 12px;">
              <canvas id="digital-human-canvas" width="600" height="270" style="display: block; width: 100%; height: 100%; cursor: pointer;"></canvas>
              
              <!-- Floating Biometric Telemetry Overlay -->
              <div style="position: absolute; top: 8px; left: 10px; pointer-events: none; font-family: 'Share Tech Mono', monospace; font-size: 0.66rem; line-height: 1.4; color: #8ce4a7; background: rgba(2,8,16,0.82); padding: 5px 9px; border-radius: 4px; border: 1px solid rgba(0,255,102,0.22);">
                <div>ACTIVE CHAKRA: <span id="human-chakra-active" style="color: #00ff66; font-weight: 800;">532nm HEART CENTER</span></div>
                <div>AURA COHERENCE: <span id="human-aura-status" style="color: #00e5ff;">94.8% [RESONANT]</span></div>
                <div>HEART RATE: <span id="human-bpm-status" style="color: #00ff66;">66 BPM [COHERENT]</span></div>
              </div>

              <div style="position: absolute; top: 8px; right: 10px; pointer-events: none; font-family: 'Share Tech Mono', monospace; font-size: 0.65rem; color: #ffaa00; background: rgba(2,8,16,0.82); padding: 4px 8px; border-radius: 4px; border: 1px solid rgba(255,170,0,0.25);">
                STRESS: <span id="human-stress-val" style="color: #00ff66; font-weight: 800;">14% (LOW)</span>
              </div>

              <div style="position: absolute; bottom: 6px; left: 10px; pointer-events: none; font-family: 'Share Tech Mono', monospace; font-size: 0.62rem; color: #00e5ff; background: rgba(2,8,16,0.75); padding: 2px 7px; border-radius: 3px;">
                ✨ CLICK ANY CHAKRA NODE ON AVATAR TO HARMONIZE
              </div>
            </div>

            <!-- Relationship Trust Network Mini-Bars -->
            <div style="display:grid; grid-template-columns: repeat(4, 1fr); gap:6px; margin-bottom:14px; background:rgba(2,10,18,0.75); border:1px solid rgba(0,229,255,0.2); border-radius:6px; padding:8px;">
              <div>
                <div style="font-size:0.6rem; color:#8ce4a7; display:flex; justify-content:space-between;"><span>FAMILY</span><span id="rel-family-val" style="color:#00ff66;">84%</span></div>
                <div style="height:4px; background:#0a1929; border-radius:2px; margin-top:3px; overflow:hidden;"><div id="rel-family-bar" style="width:84%; height:100%; background:#00ff66; transition:width 0.35s;"></div></div>
              </div>
              <div>
                <div style="font-size:0.6rem; color:#8ce4a7; display:flex; justify-content:space-between;"><span>PARTNER</span><span id="rel-partner-val" style="color:#ff4081;">78%</span></div>
                <div style="height:4px; background:#0a1929; border-radius:2px; margin-top:3px; overflow:hidden;"><div id="rel-partner-bar" style="width:78%; height:100%; background:#ff4081; transition:width 0.35s;"></div></div>
              </div>
              <div>
                <div style="font-size:0.6rem; color:#8ce4a7; display:flex; justify-content:space-between;"><span>FRIENDS</span><span id="rel-friends-val" style="color:#00e5ff;">86%</span></div>
                <div style="height:4px; background:#0a1929; border-radius:2px; margin-top:3px; overflow:hidden;"><div id="rel-friends-bar" style="width:86%; height:100%; background:#00e5ff; transition:width 0.35s;"></div></div>
              </div>
              <div>
                <div style="font-size:0.6rem; color:#8ce4a7; display:flex; justify-content:space-between;"><span>CAREER</span><span id="rel-career-val" style="color:#ffaa00;">80%</span></div>
                <div style="height:4px; background:#0a1929; border-radius:2px; margin-top:3px; overflow:hidden;"><div id="rel-career-bar" style="width:80%; height:100%; background:#ffaa00; transition:width 0.35s;"></div></div>
              </div>
            </div>

            <!-- Interactive Daily Dilemma Card -->
            <div class="dilemma-card" style="background: rgba(10,24,38,0.75); border: 1px solid rgba(0,229,255,0.3); border-radius: 6px; padding: 14px; margin-bottom: 12px;">
              <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; flex-wrap:wrap; gap:6px;">
                <span id="dilemma-category-badge" style="background: rgba(0,229,255,0.15); color: #00e5ff; font-size: 0.68rem; font-weight: 800; padding: 2px 7px; border-radius: 3px; letter-spacing: 1px;">
                  DILEMMA // CAREER VS FREEDOM
                </span>
                <span id="dilemma-cycle-badge" style="color: #8ce4a7; font-size: 0.68rem; font-family:'Share Tech Mono',monospace;">CHAPTER: 01 / 04</span>
              </div>
              <h4 id="dilemma-title" style="color: #ffffff; font-size: 0.94rem; font-weight: 800; margin: 0 0 6px 0;">
                Executive VP Promotion vs. Creative Sovereignty &amp; Dating
              </h4>
              <p id="dilemma-narrative" style="color: #b8e2c8; font-size: 0.78rem; line-height: 1.5; margin: 0 0 12px 0;">
                A tier-1 technology firm offers you an executive VP role with an +80% compensation bump. However, it requires 65-hour weeks and constant intercontinental travel, severely straining a budding romantic relationship, your weekly painting studio time, and proximity to aging parents.
              </p>

              <!-- Neural AI Co-Pilot Breakdown -->
              <div style="background: rgba(0,0,0,0.42); border-left: 3px solid #00ff66; padding: 8px 12px; border-radius: 0 4px 4px 0; margin-bottom: 12px;">
                <div style="color: #00ff66; font-size: 0.7rem; font-weight: 800; margin-bottom: 3px;">
                  🧠 THE BEST AI TOOL // NEURAL ORACLE ANALYSIS:
                </div>
                <div id="ai-oracle-advice" style="font-size: 0.72rem; color: #d0f8df; line-height: 1.4;">
                  "Immediate financial liquidity increases, but somatic nervous strain spikes by 68%. Relational intimacy and family proximity will decay without strict non-negotiable boundaries. Consider negotiating hybrid terms or launching sovereign advisory."
                </div>
              </div>

              <!-- Choice Outcome Reflection Panel (Appears after choosing!) -->
              <div id="dilemma-outcome-panel" style="display:none; background:rgba(0,22,16,0.9); border:1px solid #00ff66; border-radius:6px; padding:12px; margin-bottom:10px;">
                <div style="color:#00ff66; font-size:0.72rem; font-weight:900; margin-bottom:5px;">✨ LIFE CONSEQUENCE &amp; NEURAL FEEDBACK</div>
                <div id="dilemma-outcome-deltas" style="margin-bottom:6px;"></div>
                <div id="dilemma-outcome-story" style="font-size:0.76rem; color:#ffffff; line-height:1.45; margin-bottom:10px;"></div>
                <button type="button" id="btn-next-dilemma-chapter" style="background:#00ff66; color:#02070f; border:none; font-size:0.74rem; font-weight:900; padding:7px 14px; border-radius:4px; cursor:pointer; width:100%;">
                  NEXT LIFE CHAPTER →
                </button>
              </div>

              <!-- Interactive Decision Buttons -->
              <div class="dilemma-choices-container" id="dilemma-choices-container" style="display: flex; flex-direction: column; gap: 8px;">
                <button type="button" class="dilemma-choice-btn choice-a" data-choice="a" style="background: rgba(0,255,102,0.12); border: 1px solid rgba(0,255,102,0.4); color: #ffffff; padding: 8px 12px; font-size: 0.75rem; font-weight: 700; border-radius: 4px; cursor: pointer; text-align: left; transition: all 0.2s ease;">
                  <span style="color: #00ff66; font-weight: 900;">[CHOICE A]</span> <span id="choice-a-text">Negotiate Hybrid Advisory: Retain creative autonomy, protect family dinner &amp; budding intimacy. (+Soul, +Peace)</span>
                </button>
                <button type="button" class="dilemma-choice-btn choice-b" data-choice="b" style="background: rgba(255,170,0,0.1); border: 1px solid rgba(255,170,0,0.3); color: #ffffff; padding: 8px 12px; font-size: 0.75rem; font-weight: 700; border-radius: 4px; cursor: pointer; text-align: left; transition: all 0.2s ease;">
                  <span style="color: #ffaa00; font-weight: 900;">[CHOICE B]</span> <span id="choice-b-text">Accept Full 65hr VP Role: Maximize immediate capital &amp; prestige, pause personal dating for 18mo. (+Cash, -Vitality)</span>
                </button>
                <button type="button" class="dilemma-choice-btn choice-c" data-choice="c" style="background: rgba(0,229,255,0.1); border: 1px solid rgba(0,229,255,0.3); color: #ffffff; padding: 8px 12px; font-size: 0.75rem; font-weight: 700; border-radius: 4px; cursor: pointer; text-align: left; transition: all 0.2s ease;">
                  <span style="color: #00e5ff; font-weight: 900;">[CHOICE C]</span> <span id="choice-c-text">Launch Independent Studio: Form cooperative network, invite close friends, accept lean year. (+Sovereignty)</span>
                </button>
              </div>
            </div>

            <!-- Choice Consequence Alert Stream -->
            <div id="choice-consequence-stream" style="font-family: 'Share Tech Mono', monospace; font-size: 0.7rem; color: #8ce4a7; background: rgba(0,0,0,0.35); padding: 6px 10px; border-radius: 4px; border: 1px solid rgba(0,255,102,0.15);">
              ⟦ TRANSMISSION ⟧ Biometric avatar active. Click any chakra node or choose your path in Chapter 01.
            </div>

          </div>


          <!-- SCREEN B: THE ENTIRE SOUL CALCULATOR -->
          <div class="cockpit-screen screen-right" style="background: rgba(4,14,24,0.85); border: 1px solid rgba(0,229,255,0.35); border-radius: 8px; padding: 20px; box-shadow: 0 0 25px rgba(0,229,255,0.08); display: flex; flex-direction: column;">
            
            <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0,229,255,0.25); padding-bottom: 12px; margin-bottom: 15px;">
              <div>
                <span style="background: #00ff66; color: #030a12; font-weight: 900; font-size: 0.7rem; padding: 2px 7px; border-radius: 3px;">SCREEN B</span>
                <span style="color: #ffffff; font-weight: 800; font-size: 0.95rem; margin-left: 8px; letter-spacing: 1px;">THE ENTIRE SOUL CALCULATOR</span>
              </div>
              <div style="font-size: 0.7rem; color: #00e5ff; font-family: 'Share Tech Mono', monospace;">
                FORMULA: <span style="color: #00ff66; font-weight: 800;">(M·B·S·C)¼ ⊙ 532nm</span>
              </div>
            </div>

            <!-- Master Resonance Holographic Gauge + 4-Axis Radar Visualizer -->
            <div style="background: rgba(2,10,18,0.9); border: 1px solid rgba(0,255,102,0.3); border-radius: 6px; padding: 14px; margin-bottom: 16px;">
              <div style="display: flex; justify-content: space-around; align-items: center; flex-wrap: wrap; gap: 14px;">
                
                <!-- Circular Radial Gauge Canvas -->
                <div style="position: relative; width: 136px; height: 136px;">
                  <canvas id="soul-gauge-canvas" width="272" height="272" style="width: 136px; height: 136px; display: block;"></canvas>
                  <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); text-align: center;">
                    <div id="master-soul-percent" style="font-size: 1.4rem; font-weight: 900; color: #00ff66; line-height: 1; font-family: 'Share Tech Mono', monospace;">88%</div>
                    <div style="font-size: 0.58rem; color: #8ce4a7; letter-spacing: 1px; margin-top:2px;">EQUILIBRIUM</div>
                  </div>
                </div>

                <!-- 4-Axis Soul Geometry Radar Canvas -->
                <div style="position: relative; width: 144px; height: 144px;">
                  <canvas id="soul-radar-canvas" width="288" height="288" style="width: 144px; height: 144px; display: block;"></canvas>
                </div>

                <!-- Master Metrics Summary -->
                <div style="text-align: left; flex: 1; min-width: 180px;">
                  <div style="font-size: 0.68rem; color: #8ce4a7; margin-bottom: 4px;">HARMONIC SPECTRUM STATUS:</div>
                  <div id="master-soul-status" style="color: #ffffff; font-weight: 800; font-size: 0.9rem; margin-bottom: 6px;">
                    532nm GREEN COMMONS COHERENCE
                  </div>
                  <div id="soul-prescription-note" style="font-size: 0.71rem; color: #b8e2c8; line-height: 1.4; margin-bottom: 6px;">
                    Mind, body, soul, and relational capital are synchronized. Adjust sliders or play life chapters to watch geometry shift!
                  </div>
                  <div style="font-family: 'Share Tech Mono', monospace; font-size: 0.68rem; color: #00e5ff;">
                    SIGHT RX SYNC: <span id="soul-rx-factor" style="color: #00ff66;">20/20 [OPTIMAL 1.00x]</span>
                  </div>
                </div>

              </div>
            </div>

            <!-- The 4 Fundamental Pillars Grid (Live Updating Sub-Metrics!) -->
            <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-bottom: 16px;">
              
              <!-- PILLAR 1: MIND -->
              <div style="background: rgba(5,15,25,0.7); border: 1px solid rgba(0,229,255,0.25); border-radius: 6px; padding: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                  <span style="color: #00e5ff; font-weight: 800; font-size: 0.75rem;">1. MIND (Ψ_mind)</span>
                  <span id="val-pillar-mind" style="color: #ffffff; font-weight: 800; font-size: 0.78rem;">86%</span>
                </div>
                <div style="background: rgba(0,0,0,0.5); height: 6px; border-radius: 3px; overflow: hidden; margin-bottom: 6px;">
                  <div id="bar-pillar-mind" style="width: 86%; height: 100%; background: linear-gradient(90deg, #00e5ff, #00ff66); transition: width 0.4s ease;"></div>
                </div>
                <div id="sub-pillar-mind" style="font-size: 0.65rem; color: #8ce4a7; line-height: 1.3;">
                  Clarity: High &bull; Cognitive load: 14% &bull; Focus: 4.3 GHz
                </div>
              </div>

              <!-- PILLAR 2: BODY -->
              <div style="background: rgba(5,15,25,0.7); border: 1px solid rgba(0,255,102,0.25); border-radius: 6px; padding: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                  <span style="color: #00ff66; font-weight: 800; font-size: 0.75rem;">2. BODY (Φ_body)</span>
                  <span id="val-pillar-body" style="color: #ffffff; font-weight: 800; font-size: 0.78rem;">82%</span>
                </div>
                <div style="background: rgba(0,0,0,0.5); height: 6px; border-radius: 3px; overflow: hidden; margin-bottom: 6px;">
                  <div id="bar-pillar-body" style="width: 82%; height: 100%; background: linear-gradient(90deg, #aeea00, #00ff66); transition: width 0.4s ease;"></div>
                </div>
                <div id="sub-pillar-body" style="font-size: 0.65rem; color: #8ce4a7; line-height: 1.3;">
                  Vitality: 82% &bull; Vagal tone: Calm &bull; Recovery: 7.7 hrs
                </div>
              </div>

              <!-- PILLAR 3: SOUL -->
              <div style="background: rgba(5,15,25,0.7); border: 1px solid rgba(213,0,249,0.25); border-radius: 6px; padding: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                  <span style="color: #d500f9; font-weight: 800; font-size: 0.75rem;">3. SOUL (Ω_soul)</span>
                  <span id="val-pillar-soul" style="color: #ffffff; font-weight: 800; font-size: 0.78rem;">94%</span>
                </div>
                <div style="background: rgba(0,0,0,0.5); height: 6px; border-radius: 3px; overflow: hidden; margin-bottom: 6px;">
                  <div id="bar-pillar-soul" style="width: 94%; height: 100%; background: linear-gradient(90deg, #d500f9, #00ff66); transition: width 0.4s ease;"></div>
                </div>
                <div id="sub-pillar-soul" style="font-size: 0.65rem; color: #8ce4a7; line-height: 1.3;">
                  532nm lock: 94% &bull; Inner peace: Deep &bull; Alignment: Radiant
                </div>
              </div>

              <!-- PILLAR 4: LIFE CAPITAL -->
              <div style="background: rgba(5,15,25,0.7); border: 1px solid rgba(255,170,0,0.25); border-radius: 6px; padding: 10px;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                  <span style="color: #ffaa00; font-weight: 800; font-size: 0.75rem;">4. LIFE CAPITAL (Γ_cap)</span>
                  <span id="val-pillar-capital" style="color: #ffffff; font-weight: 800; font-size: 0.78rem;">89%</span>
                </div>
                <div style="background: rgba(0,0,0,0.5); height: 6px; border-radius: 3px; overflow: hidden; margin-bottom: 6px;">
                  <div id="bar-pillar-capital" style="width: 89%; height: 100%; background: linear-gradient(90deg, #ffaa00, #00ff66); transition: width 0.4s ease;"></div>
                </div>
                <div id="sub-pillar-capital" style="font-size: 0.65rem; color: #8ce4a7; line-height: 1.3;">
                  Trust index: 89% &bull; Runway cushion: Strong &bull; Sovereignty: High
                </div>
              </div>

            </div>

            <!-- Fine-Tuning Calibration Sliders -->
            <div style="background: rgba(0,0,0,0.4); border: 1px solid rgba(0,255,102,0.15); border-radius: 6px; padding: 12px; margin-bottom: 14px;">
              <div style="font-size: 0.72rem; color: #8ce4a7; font-weight: 700; margin-bottom: 8px;">
                SOUL VARIABLE FINE-TUNING &amp; REAL-TIME EXPERIMENTATION:
              </div>
              <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 8px;">
                <div>
                  <div style="display: flex; justify-content: space-between; font-size: 0.68rem; color: #b8e2c8; margin-bottom: 2px;">
                    <span>COGNITIVE FOCUS:</span>
                    <span id="slider-focus-val" style="color: #00e5ff;">86%</span>
                  </div>
                  <input type="range" id="slider-focus" min="10" max="100" value="86" style="width: 100%; accent-color: #00e5ff; cursor: pointer;">
                </div>
                <div>
                  <div style="display: flex; justify-content: space-between; font-size: 0.68rem; color: #b8e2c8; margin-bottom: 2px;">
                    <span>RELATIONAL TRUST:</span>
                    <span id="slider-trust-val" style="color: #ffaa00;">89%</span>
                  </div>
                  <input type="range" id="slider-trust" min="10" max="100" value="89" style="width: 100%; accent-color: #ffaa00; cursor: pointer;">
                </div>
                <div>
                  <div style="display: flex; justify-content: space-between; font-size: 0.68rem; color: #b8e2c8; margin-bottom: 2px;">
                    <span>532nm GREEN LOCK:</span>
                    <span id="slider-green-val" style="color: #00ff66;">94%</span>
                  </div>
                  <input type="range" id="slider-green" min="10" max="100" value="94" style="width: 100%; accent-color: #00ff66; cursor: pointer;">
                </div>
                <div>
                  <div style="display: flex; justify-content: space-between; font-size: 0.68rem; color: #b8e2c8; margin-bottom: 2px;">
                    <span>CIRCADIAN VITALITY:</span>
                    <span id="slider-time-val" style="color: #d500f9;">82%</span>
                  </div>
                  <input type="range" id="slider-time" min="10" max="100" value="82" style="width: 100%; accent-color: #d500f9; cursor: pointer;">
                </div>
              </div>
            </div>

            <!-- Soul Prescription Action Rail -->
            <div style="display: flex; gap: 8px; flex-wrap:wrap; margin-top: auto;">
              <button type="button" id="btn-recalibrate-soul" style="flex: 1; background: #00ff66; color: #02070f; border: none; font-size: 0.74rem; font-weight: 900; padding: 8px 12px; border-radius: 4px; cursor: pointer; box-shadow: 0 0 10px rgba(0,255,102,0.3);">
                ⚡ RECALIBRATE TO 532nm EQUILIBRIUM
              </button>
              <button type="button" id="btn-copy-soul-report" style="background: rgba(0,229,255,0.16); color: #00e5ff; border: 1px solid rgba(0,229,255,0.45); font-size: 0.72rem; font-weight: 800; padding: 8px 12px; border-radius: 4px; cursor: pointer;">
                📋 COPY SNAPSHOT
              </button>
              <button type="button" id="btn-reset-soul" style="background: rgba(255,255,255,0.08); color: #8ce4a7; border: 1px solid rgba(255,255,255,0.2); font-size: 0.72rem; font-weight: 700; padding: 8px 12px; border-radius: 4px; cursor: pointer;">
                ↺ RESET
              </button>
            </div>

          </div>

        </div>

      </div>


      <!-- =========================================================================
           PART 2.5: INTERACTIVE REAL-WORLD TECH LEVELS // LIFE ERRANDS & LOGISTICS
           LEVEL 01: GOING TO THE BANK (PAYDAY CYCLES + CUSTOM TRANSFERS)
           LEVEL 02: LOCAL BRAND GROCERY STORES (5 AUTHENTIC STORE FLYERS & WEEKLY DEALS)
           LEVEL 03: PHARMACY & HOUSEHOLD BILLS OPTIMIZER (REAL BURN REDUCTION)
           LEVEL 04: DYNAMIC MASTER FREEDOM DASHBOARD + CLAIMABLE BONUS
           ========================================================================= -->
      <div class="real-world-levels-wrapper" id="real-world-levels-experience" style="margin-top: 35px; border-top: 2px solid rgba(0,255,102,0.35); padding-top: 30px;">
        
        <div style="text-align: center; margin-bottom: 22px;">
          <div style="display: inline-block; background: rgba(0,255,102,0.12); border: 1px solid #00ff66; padding: 4px 14px; border-radius: 4px; font-size: 0.75rem; font-weight: 800; color: #00ff66; letter-spacing: 2px; margin-bottom: 8px;">
            ⟬ INTERACTIVE REAL-WORLD LEVELS // PLAYABLE DIGITAL LIFE TECH ⟭
          </div>
          <h3 style="color: #ffffff; font-size: 1.35rem; font-weight: 800; margin: 0 0 8px 0; letter-spacing: 1px;">
            LEVELS 01 - 04: GOING TO THE BANK &amp; LOCAL BRAND GROCERY STORES WITH WEEKLY DEALS
          </h3>
          <p style="color: #8ce4a7; font-size: 0.8rem; max-width: 880px; margin: 0 auto; line-height: 1.5;">
            Play every real-world errand sequentially just like the calibration steps from Step 1: Run paydays and transfers at the <strong>Bank &amp; ATM</strong>, shop authentic store-specific weekly circulars across <strong>Kroger, Trader Joe's, Aldi, Whole Foods &amp; Meijer</strong>, slash household utility bills, and unlock your live <strong>Master Sovereign Freedom Bonus</strong>!
          </p>
        </div>

        <!-- Level Sequential Stepper Tabs Rail -->
        <div class="level-stepper-rail" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 8px; margin-bottom: 22px;">
          
          <button type="button" class="level-step-btn active" data-level="1" id="level-step-btn-1" style="background: rgba(0,255,102,0.15); border: 1px solid #00ff66; border-radius: 6px; padding: 10px 12px; text-align: left; cursor: pointer; transition: all 0.2s ease;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 3px;">
              <span style="background: #00ff66; color: #02070f; font-size: 0.65rem; font-weight: 900; padding: 2px 6px; border-radius: 3px;">LEVEL 01</span>
              <span id="lvl-badge-1" style="font-size: 0.68rem; color: #00ff66; font-weight: 800;">ACTIVE</span>
            </div>
            <div style="color: #ffffff; font-size: 0.82rem; font-weight: 800;">GOING TO THE BANK</div>
            <div style="font-size: 0.68rem; color: #8ce4a7;">Payday Cycles &bull; ATM &bull; Transfers</div>
          </button>

          <button type="button" class="level-step-btn" data-level="2" id="level-step-btn-2" style="background: rgba(5,15,25,0.7); border: 1px solid rgba(0,229,255,0.3); border-radius: 6px; padding: 10px 12px; text-align: left; cursor: pointer; transition: all 0.2s ease;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 3px;">
              <span style="background: #00e5ff; color: #02070f; font-size: 0.65rem; font-weight: 900; padding: 2px 6px; border-radius: 3px;">LEVEL 02</span>
              <span id="lvl-badge-2" style="font-size: 0.68rem; color: #8ce4a7;">5 STORES LIVE</span>
            </div>
            <div style="color: #ffffff; font-size: 0.82rem; font-weight: 800;">LOCAL BRAND GROCERY STORE</div>
            <div style="font-size: 0.68rem; color: #8ce4a7;">Weekly Flyers &bull; Budget &bull; Receipt</div>
          </button>

          <button type="button" class="level-step-btn" data-level="3" id="level-step-btn-3" style="background: rgba(5,15,25,0.7); border: 1px solid rgba(0,229,255,0.3); border-radius: 6px; padding: 10px 12px; text-align: left; cursor: pointer; transition: all 0.2s ease;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 3px;">
              <span style="background: #d500f9; color: #ffffff; font-size: 0.65rem; font-weight: 900; padding: 2px 6px; border-radius: 3px;">LEVEL 03</span>
              <span id="lvl-badge-3" style="font-size: 0.68rem; color: #8ce4a7;">OPTIMIZER</span>
            </div>
            <div style="color: #ffffff; font-size: 0.82rem; font-weight: 800;">PHARMACY &amp; UTILITIES</div>
            <div style="font-size: 0.68rem; color: #8ce4a7;">Rx Refill &bull; Cut Monthly Burn</div>
          </button>

          <button type="button" class="level-step-btn" data-level="4" id="level-step-btn-4" style="background: rgba(5,15,25,0.7); border: 1px solid rgba(0,229,255,0.3); border-radius: 6px; padding: 10px 12px; text-align: left; cursor: pointer; transition: all 0.2s ease;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 3px;">
              <span style="background: #ffaa00; color: #02070f; font-size: 0.65rem; font-weight: 900; padding: 2px 6px; border-radius: 3px;">LEVEL 04</span>
              <span id="lvl-badge-4" style="font-size: 0.68rem; color: #8ce4a7;">LIVE SCORE</span>
            </div>
            <div style="color: #ffffff; font-size: 0.82rem; font-weight: 800;">MASTER FREEDOM STATUS</div>
            <div style="font-size: 0.68rem; color: #8ce4a7;">Live Audit &bull; Claim Trophy</div>
          </button>

        </div>


        <!-- ===================================================================
             LEVEL 01 DISPLAY CONTAINER: GOING TO THE BANK & ATM LIQUIDITY RUN
             =================================================================== -->
        <div class="level-content-pane" id="level-pane-1" style="display: block; background: rgba(3,12,22,0.9); border: 1px solid rgba(0,255,102,0.35); border-radius: 8px; padding: 20px; box-shadow: 0 0 25px rgba(0,255,102,0.08); margin-bottom: 25px;">
          
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0,255,102,0.25); padding-bottom: 12px; margin-bottom: 16px; flex-wrap: wrap; gap: 10px;">
            <div>
              <span style="background: #00ff66; color: #030a12; font-weight: 900; font-size: 0.72rem; padding: 2px 8px; border-radius: 3px;">LEVEL 01 ARENA</span>
              <span style="color: #ffffff; font-weight: 800; font-size: 1.05rem; margin-left: 10px; letter-spacing: 1px;">GOING TO THE BANK // LIVE ATM &amp; LIQUIDITY CONSOLE</span>
            </div>
            
            <div style="display: flex; align-items: center; gap: 8px; flex-wrap:wrap;">
              <span id="bank-cycle-label" style="font-family:'Share Tech Mono',monospace; font-size:0.72rem; color:#00e5ff; background:rgba(0,229,255,0.12); border:1px solid rgba(0,229,255,0.35); padding:4px 9px; border-radius:4px;">PAY PERIOD: #01</span>
              <select id="bank-institution-select" style="background: #01060d; color: #00ff66; border: 1px solid rgba(0,255,102,0.4); font-size: 0.72rem; padding: 4px 10px; border-radius: 4px; font-weight: 700; cursor: pointer;">
                <option value="chase" selected>🏦 Chase / Tier-1 Commercial Bank (4.10% APY)</option>
                <option value="credit_union">🏛️ First Community Credit Union (0 Fees, 4.65% APY)</option>
                <option value="sovereign_defi">⚡ High-Yield Sovereign Treasury (5.10% APY)</option>
              </select>
              <button type="button" id="btn-bank-next-payday" style="background:#00e5ff; color:#02070f; border:none; font-size:0.72rem; font-weight:900; padding:5px 12px; border-radius:4px; cursor:pointer;">
                📅 ADVANCE TO NEXT PAYDAY (+$2,850)
              </button>
            </div>
          </div>

          <!-- Real-Time Bank Account Cards Grid -->
          <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin-bottom: 18px;">
            
            <div style="background: rgba(5,16,28,0.8); border: 1px solid rgba(0,229,255,0.3); border-radius: 6px; padding: 12px;">
              <div style="font-size: 0.68rem; color: #8ce4a7; margin-bottom: 2px;">CHECKING ACCOUNT (DEBIT):</div>
              <div id="bank-checking-val" style="font-size: 1.25rem; font-weight: 900; color: #00e5ff; font-family: 'Share Tech Mono', monospace;">$1,420.00</div>
              <div style="font-size: 0.65rem; color: #b8e2c8; margin-top: 4px;">Linked to Level 02 Grocery Checkout</div>
            </div>

            <div style="background: rgba(5,16,28,0.8); border: 1px solid rgba(0,255,102,0.3); border-radius: 6px; padding: 12px;">
              <div style="font-size: 0.68rem; color: #8ce4a7; margin-bottom: 2px;">HIGH-YIELD SAVINGS (RESERVE):</div>
              <div id="bank-savings-val" style="font-size: 1.25rem; font-weight: 900; color: #00ff66; font-family: 'Share Tech Mono', monospace;">$5,800.00</div>
              <div id="bank-savings-apy-sub" style="font-size: 0.65rem; color: #b8e2c8; margin-top: 4px;">Earning +$19.82/mo at 4.10% APY</div>
            </div>

            <div style="background: rgba(5,16,28,0.8); border: 1px solid rgba(255,80,80,0.3); border-radius: 6px; padding: 12px;">
              <div style="font-size: 0.68rem; color: #ff8888; margin-bottom: 2px;">REVOLVING CREDIT CARD:</div>
              <div id="bank-debt-val" style="font-size: 1.25rem; font-weight: 900; color: #ff5555; font-family: 'Share Tech Mono', monospace;">-$1,650.00</div>
              <div id="bank-debt-apr-sub" style="font-size: 0.65rem; color: #ffaaaa; margin-top: 4px;">24.9% APR &bull; Bleed: $34.24/mo</div>
            </div>

            <div style="background: rgba(5,16,28,0.8); border: 1px solid rgba(255,170,0,0.3); border-radius: 6px; padding: 12px;">
              <div style="font-size: 0.68rem; color: #ffaa00; margin-bottom: 2px;">FINANCIAL FREEDOM RUNWAY:</div>
              <div id="bank-runway-val" style="font-size: 1.25rem; font-weight: 900; color: #ffaa00; font-family: 'Share Tech Mono', monospace;">3.6 MONTHS</div>
              <div id="bank-burn-sub" style="font-size: 0.65rem; color: #ffd680; margin-top: 4px;">Monthly burn: $2,000/mo (optimize in Lv 3)</div>
            </div>

          </div>

          <!-- Interactive ATM Transfer & Custom Debt Payment Bar -->
          <div style="background:rgba(4,12,24,0.92); border:1px solid rgba(0,229,255,0.28); border-radius:6px; padding:12px 14px; margin-bottom:16px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
            <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
              <span style="font-size:0.72rem; color:#00e5ff; font-weight:800;">💳 ATM / CUSTOM TRANSFER:</span>
              <input type="number" id="bank-custom-amount" value="250" min="10" max="50000" step="10" style="width:92px; background:#01060d; color:#ffffff; border:1px solid rgba(0,229,255,0.45); border-radius:4px; padding:5px 8px; font-family:'Share Tech Mono',monospace; font-size:0.78rem;" />
            </div>
            <div style="display:flex; gap:6px; flex-wrap:wrap;">
              <button type="button" id="btn-atm-to-savings" style="background:rgba(0,255,102,0.16); border:1px solid #00ff66; color:#00ff66; font-size:0.7rem; font-weight:800; padding:6px 10px; border-radius:4px; cursor:pointer;">CHECKING → SAVINGS</button>
              <button type="button" id="btn-atm-to-checking" style="background:rgba(0,229,255,0.16); border:1px solid #00e5ff; color:#00e5ff; font-size:0.7rem; font-weight:800; padding:6px 10px; border-radius:4px; cursor:pointer;">SAVINGS → CHECKING</button>
              <button type="button" id="btn-atm-pay-debt" style="background:rgba(255,170,0,0.16); border:1px solid #ffaa00; color:#ffaa00; font-size:0.7rem; font-weight:800; padding:6px 10px; border-radius:4px; cursor:pointer;">PAY CREDIT CARD</button>
            </div>
          </div>

          <!-- Interactive Banking Situation Deck (One Allocation Per Pay Period!) -->
          <div style="background: rgba(8,20,32,0.9); border: 1px solid rgba(0,255,102,0.25); border-radius: 6px; padding: 16px; margin-bottom: 14px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px; flex-wrap:wrap; gap:6px;">
              <span style="color: #00ff66; font-size: 0.72rem; font-weight: 800; letter-spacing: 1px;">
                LIVE BANKING SCENARIO // PAYCHECK DIRECT DEPOSIT
              </span>
              <span id="bank-paycheck-status" style="font-size: 0.7rem; color: #00ff66; font-family: 'Share Tech Mono', monospace; background:rgba(0,255,102,0.12); padding:2px 8px; border-radius:3px;">+$2,850.00 READY TO ALLOCATE</span>
            </div>
            
            <h4 style="color: #ffffff; font-size: 0.95rem; font-weight: 800; margin: 0 0 6px 0;">
              Bi-Weekly Paycheck Direct Deposit: +$2,850.00
            </h4>
            <p style="color: #b8e2c8; font-size: 0.78rem; line-height: 1.5; margin: 0 0 14px 0;">
              Choose your smart allocation strategy for this pay period (or use custom ATM transfers above), then head to <strong>Level 02 Grocery Store</strong> to shop weekly deals with your checking card!
            </p>

            <div class="bank-actions-grid" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 10px;">
              <button type="button" class="bank-action-btn" id="btn-bank-kill-debt" style="background: rgba(0,255,102,0.12); border: 1px solid #00ff66; color: #ffffff; padding: 10px 14px; border-radius: 5px; font-size: 0.75rem; font-weight: 700; text-align: left; cursor: pointer; transition: all 0.2s ease;">
                <div style="color: #00ff66; font-weight: 900; margin-bottom: 2px;">⚡ ACTION 1: WIPE OUT CREDIT CARD &amp; DEPOSIT REST</div>
                <div style="font-size: 0.68rem; color: #b8e2c8;">Pays card in full from paycheck and puts the rest into Checking. Eliminates 24.9% APR bleed!</div>
              </button>

              <button type="button" class="bank-action-btn" id="btn-bank-split-strategy" style="background: rgba(0,229,255,0.12); border: 1px solid #00e5ff; color: #ffffff; padding: 10px 14px; border-radius: 5px; font-size: 0.75rem; font-weight: 700; text-align: left; cursor: pointer; transition: all 0.2s ease;">
                <div style="color: #00e5ff; font-weight: 900; margin-bottom: 2px;">⚖️ ACTION 2: BALANCED 50/30/20 ALLOCATION</div>
                <div style="font-size: 0.68rem; color: #b8e2c8;">$1,000 to HYSA Reserve, $850 to Debt Paydown, $1,000 to Checking for groceries &amp; rent.</div>
              </button>

              <button type="button" class="bank-action-btn" id="btn-bank-ai-dispute" style="background: rgba(255,170,0,0.12); border: 1px solid #ffaa00; color: #ffffff; padding: 10px 14px; border-radius: 5px; font-size: 0.75rem; font-weight: 700; text-align: left; cursor: pointer; transition: all 0.2s ease;">
                <div style="color: #ffaa00; font-weight: 900; margin-bottom: 2px;">🛡️ ACTION 3: AI FEE WAIVER &amp; APR NEGOTIATOR</div>
                <div style="font-size: 0.68rem; color: #b8e2c8;">Refunds $35 hidden fee &amp; slashes Credit Card APR from 24.9% down to 13.9% (one-time per bank).</div>
              </button>
            </div>
          </div>

          <!-- Live Bank Statement Feed -->
          <div id="bank-terminal-feed" style="font-family: 'Share Tech Mono', monospace; font-size: 0.7rem; color: #8ce4a7; background: #010408; padding: 8px 12px; border-radius: 4px; border: 1px solid rgba(0,255,102,0.2); max-height:92px; overflow-y:auto;">
            <div>⟦ BANK ATM TERMINAL ⟧ Connected to secure core. Paycheck #01 ready for allocation.</div>
          </div>

        </div>


        <!-- ===================================================================
             LEVEL 02 DISPLAY CONTAINER: LOCAL BRAND NAME GROCERY STORE & WEEKLY DEALS
             =================================================================== -->
        <div class="level-content-pane" id="level-pane-2" style="display: none; background: rgba(3,12,22,0.9); border: 1px solid rgba(0,229,255,0.35); border-radius: 8px; padding: 20px; box-shadow: 0 0 25px rgba(0,229,255,0.08); margin-bottom: 25px;">
          
          <!-- Top Grocery Header Bar -->
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(0,229,255,0.25); padding-bottom: 12px; margin-bottom: 16px; flex-wrap: wrap; gap: 10px;">
            <div>
              <span style="background: #00e5ff; color: #030a12; font-weight: 900; font-size: 0.72rem; padding: 2px 8px; border-radius: 3px;">LEVEL 02 ARENA</span>
              <span style="color: #ffffff; font-weight: 800; font-size: 1.05rem; margin-left: 10px; letter-spacing: 1px;">LOCAL BRAND GROCERY STORE &amp; WEEKLY CIRCULAR DEALS</span>
            </div>
            
            <!-- Store Selector -->
            <div style="display: flex; align-items: center; gap: 8px; flex-wrap:wrap;">
              <span style="font-size: 0.7rem; color: #8ce4a7; font-weight: 700;">CHOOSE LOCAL BRAND:</span>
              <select id="grocery-brand-select" style="background: #01060d; color: #00e5ff; border: 1px solid rgba(0,229,255,0.4); font-size: 0.72rem; padding: 5px 10px; border-radius: 4px; font-weight: 700; cursor: pointer;">
                <option value="kroger" selected>🛒 KROGER // Mega-Event &amp; Digital Coupons</option>
                <option value="trader_joes">🌻 TRADER JOE'S // Fearless Flyer Organics</option>
                <option value="aldi">🪙 ALDI // Weekly Red-Hot Aldi Finds</option>
                <option value="whole_foods">🌿 WHOLE FOODS // Prime 532nm Organic Deals</option>
                <option value="meijer">🍎 MEIJER // mPerks Bulk Family Circular</option>
              </select>
            </div>
          </div>

          <!-- Grocery Store Aisle Banner & Weekly Budget Tracker -->
          <div style="background: linear-gradient(135deg, rgba(0,229,255,0.1) 0%, rgba(0,255,102,0.08) 100%); border: 1px solid rgba(0,229,255,0.3); border-radius: 6px; padding: 12px 16px; margin-bottom: 14px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px;">
            <div style="flex:1; min-width:240px;">
              <div style="color: #00e5ff; font-weight: 900; font-size: 0.86rem; letter-spacing: 1px;" id="grocery-store-headline">
                KROGER SUPERMARKET // THIS WEEK'S OFFICIAL DIGITAL CIRCULAR
              </div>
              <div id="grocery-store-sub" style="color: #b8e2c8; font-size: 0.74rem; line-height: 1.4; margin-top: 3px;">
                Clip Kroger Digital Coupons &amp; 2x Fuel Points! Stay under your $75 weekly family budget while maximizing 532nm nutrient vitality.
              </div>
              <!-- Weekly Budget Progress Bar -->
              <div style="margin-top:8px;">
                <div style="display:flex; justify-content:space-between; font-size:0.66rem; font-family:'Share Tech Mono',monospace; color:#8ce4a7; margin-bottom:3px;">
                  <span>WEEKLY BUDGET TARGET ($75.00):</span>
                  <span id="grocery-budget-status" style="color:#00ff66;">$75.00 REMAINING</span>
                </div>
                <div style="height:6px; background:rgba(0,0,0,0.55); border-radius:3px; overflow:hidden;">
                  <div id="grocery-budget-fill" style="width:0%; height:100%; background:linear-gradient(90deg, #00ff66, #00e5ff); transition:width 0.3s ease;"></div>
                </div>
              </div>
            </div>
            
            <div style="display: flex; gap: 10px; align-items: center;">
              <div style="background: rgba(0,0,0,0.5); padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(0,255,102,0.3); text-align: center;">
                <div style="font-size: 0.65rem; color: #8ce4a7;">COUPON SAVINGS:</div>
                <div id="cart-savings-display" style="color: #00ff66; font-weight: 900; font-size: 1.1rem; font-family: 'Share Tech Mono', monospace;">-$0.00</div>
              </div>
              <div style="background: rgba(0,0,0,0.5); padding: 6px 12px; border-radius: 4px; border: 1px solid rgba(0,229,255,0.3); text-align: center;">
                <div style="font-size: 0.65rem; color: #8ce4a7;">CHECKOUT TOTAL:</div>
                <div id="cart-total-display" style="color: #00e5ff; font-weight: 900; font-size: 1.1rem; font-family: 'Share Tech Mono', monospace;">$0.00</div>
              </div>
            </div>
          </div>

          <!-- Category Filter Pills -->
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:12px;">
            <div style="display:flex; gap:6px; flex-wrap:wrap;" id="grocery-cat-bar">
              <button type="button" class="grocery-cat-pill active" data-cat="all">ALL WEEKLY DEALS</button>
              <button type="button" class="grocery-cat-pill" data-cat="produce">🥬 PRODUCE</button>
              <button type="button" class="grocery-cat-pill" data-cat="protein">🐟 PROTEIN</button>
              <button type="button" class="grocery-cat-pill" data-cat="pantry">🥛 DAIRY &amp; PANTRY</button>
              <button type="button" class="grocery-cat-pill" data-cat="family">👶 FAMILY &amp; HOME</button>
            </div>
            <span id="grocery-store-perk-badge" style="font-size:0.68rem; color:#00ff66; font-family:'Share Tech Mono',monospace;">
              ★ STORE PERK: 2x FUEL POINTS + DIGITAL CLIP
            </span>
          </div>

          <!-- Dynamic Store-Specific Weekly Deals Grid (Populated by JS per store!) -->
          <div class="weekly-deals-catalog" id="weekly-deals-catalog" style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 12px; margin-bottom: 18px;">
          </div>

          <!-- Checkout Register & Cart Summary Station -->
          <div style="background: rgba(4,10,18,0.95); border: 1px solid rgba(0,229,255,0.3); border-radius: 6px; padding: 16px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; flex-wrap: wrap; gap: 8px;">
              <div>
                <span style="color: #ffffff; font-weight: 800; font-size: 0.9rem;">🛒 YOUR GROCERY CART:</span>
                <span id="cart-item-count" style="color: #00e5ff; font-weight: 700; font-size: 0.8rem; margin-left: 6px;">0 Items</span>
                <span id="grocery-bank-balance-pill" style="font-family:'Share Tech Mono',monospace; font-size:0.7rem; color:#8ce4a7; margin-left:10px;">CHECKING: $1,420.00</span>
              </div>
              <div style="font-family: 'Share Tech Mono', monospace; font-size: 0.72rem; color: #8ce4a7;">
                NUTRITIONAL CLARITY: <span id="cart-vitality-score" style="color: #00ff66; font-weight: 800;">75% [BASELINE]</span>
              </div>
            </div>

            <!-- Active Cart Items List with +/-/Remove controls -->
            <div id="cart-items-list" style="font-size: 0.72rem; color: #b8e2c8; background: #010408; border: 1px solid rgba(255,255,255,0.1); border-radius: 4px; padding: 8px 12px; min-height: 48px; max-height: 150px; overflow-y: auto; margin-bottom: 12px;">
              <span style="color: #64748b;">Cart is empty. Click any weekly deal button above to clip digital coupons and build your cart!</span>
            </div>

            <!-- Checkout Action Bar -->
            <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
              <button type="button" id="btn-clear-grocery-cart" style="background: rgba(255,60,60,0.12); border: 1px solid rgba(255,60,60,0.3); color: #ff6666; font-size: 0.7rem; font-weight: 700; padding: 6px 12px; border-radius: 4px; cursor: pointer;">
                ↺ EMPTY CART
              </button>

              <button type="button" id="btn-checkout-grocery" style="background: #00ff66; color: #02070f; border: none; font-size: 0.8rem; font-weight: 900; padding: 10px 18px; border-radius: 4px; cursor: pointer; box-shadow: 0 0 14px rgba(0,255,102,0.4);">
                💳 SCAN &amp; PAY FROM BANK CHECKING WITH DIGITAL COUPONS
              </button>
            </div>

            <!-- Receipt & Impact Feed -->
            <div id="grocery-receipt-feed" style="margin-top: 10px; font-family: 'Share Tech Mono', monospace; font-size: 0.7rem; color: #8ce4a7; line-height: 1.4;">
              ⟦ CASHIER SCANNER ⟧ Ready for checkout. Digital coupons automatically apply at register.
            </div>

            <!-- Printable Digital Receipt Ticket Container -->
            <div id="grocery-digital-receipt" style="display:none;"></div>

          </div>

        </div>


        <!-- ===================================================================
             LEVEL 03 DISPLAY CONTAINER: PHARMACY, HEALTH & HOUSEHOLD UTILITIES
             =================================================================== -->
        <div class="level-content-pane" id="level-pane-3" style="display: none; background: rgba(3,12,22,0.9); border: 1px solid rgba(213,0,249,0.35); border-radius: 8px; padding: 20px; box-shadow: 0 0 25px rgba(213,0,249,0.08); margin-bottom: 25px;">
          
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(213,0,249,0.25); padding-bottom: 12px; margin-bottom: 16px; flex-wrap:wrap; gap:8px;">
            <div>
              <span style="background: #d500f9; color: #ffffff; font-weight: 900; font-size: 0.72rem; padding: 2px 8px; border-radius: 3px;">LEVEL 03 ARENA</span>
              <span style="color: #ffffff; font-weight: 800; font-size: 1.05rem; margin-left: 10px; letter-spacing: 1px;">PHARMACY, WELLNESS &amp; HOUSEHOLD BILLS OPTIMIZER</span>
            </div>
            <div style="font-size: 0.72rem; color: #00ff66; font-family: 'Share Tech Mono', monospace;">
              MONTHLY SAVINGS LOCKED: <span id="lvl3-monthly-saved" style="font-weight: 900;">$0/MO</span>
            </div>
          </div>

          <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 12px; margin-bottom: 16px;">
            
            <!-- Bill 1: Pharmacy Prescription Pick-Up -->
            <div style="background: rgba(6,16,28,0.8); border: 1px solid rgba(0,255,102,0.3); border-radius: 6px; padding: 14px;">
              <div style="color: #00ff66; font-weight: 800; font-size: 0.85rem; margin-bottom: 4px;">💊 CVS / COMMUNITY PHARMACY RX</div>
              <div style="font-size: 0.74rem; color: #b8e2c8; line-height: 1.4; margin-bottom: 10px;">
                Refill sight prescription &amp; cellular phototherapy vitamins (D3/K2, Omega-3). Generic coupon cuts copay from $65 → $25!
              </div>
              <button type="button" class="bill-opt-btn" id="btn-fulfill-rx" style="background: rgba(0,255,102,0.15); border: 1px solid #00ff66; color: #ffffff; font-size: 0.72rem; font-weight: 800; padding: 7px 12px; border-radius: 4px; cursor: pointer; width:100%;">
                ✓ REFILL RX WITH COUPON (-$25 // SAVE $40/MO)
              </button>
            </div>

            <!-- Bill 2: Gigabit Fiber & Mobile Bundle -->
            <div style="background: rgba(6,16,28,0.8); border: 1px solid rgba(213,0,249,0.3); border-radius: 6px; padding: 14px;">
              <div style="color: #d500f9; font-weight: 800; font-size: 0.85rem; margin-bottom: 4px;">📡 FIBER INTERNET &amp; MOBILE PLAN</div>
              <div style="font-size: 0.74rem; color: #b8e2c8; line-height: 1.4; margin-bottom: 10px;">
                Current bundle: $165/mo. Deploy AI Retention Negotiator to switch to loyalty tier &amp; MVNO line for $95/mo.
              </div>
              <button type="button" class="bill-opt-btn" id="btn-negotiate-utilities" style="background: rgba(213,0,249,0.15); border: 1px solid #d500f9; color: #ffffff; font-size: 0.72rem; font-weight: 800; padding: 7px 12px; border-radius: 4px; cursor: pointer; width:100%;">
                🤖 NEGOTIATE TELECOM BILL (SAVE $70/MO)
              </button>
            </div>

            <!-- Bill 3: Home Electric & Off-Peak Smart Grid -->
            <div style="background: rgba(6,16,28,0.8); border: 1px solid rgba(0,229,255,0.3); border-radius: 6px; padding: 14px;">
              <div style="color: #00e5ff; font-weight: 800; font-size: 0.85rem; margin-bottom: 4px;">⚡ ELECTRIC &amp; CLEAN ENERGY GRID</div>
              <div style="font-size: 0.74rem; color: #b8e2c8; line-height: 1.4; margin-bottom: 10px;">
                Current electric bill: $180/mo. Enable off-peak smart thermostat &amp; community solar credit to drop bill by $55/mo!
              </div>
              <button type="button" class="bill-opt-btn" id="btn-opt-electric" style="background: rgba(0,229,255,0.15); border: 1px solid #00e5ff; color: #ffffff; font-size: 0.72rem; font-weight: 800; padding: 7px 12px; border-radius: 4px; cursor: pointer; width:100%;">
                ☀️ ENROLL COMMUNITY SOLAR (SAVE $55/MO)
              </button>
            </div>

            <!-- Bill 4: Subscription Audit -->
            <div style="background: rgba(6,16,28,0.8); border: 1px solid rgba(255,170,0,0.3); border-radius: 6px; padding: 14px;">
              <div style="color: #ffaa00; font-weight: 800; font-size: 0.85rem; margin-bottom: 4px;">🧹 GHOST SUBSCRIPTION CLEANER</div>
              <div style="font-size: 0.74rem; color: #b8e2c8; line-height: 1.4; margin-bottom: 10px;">
                AI scan detected 3 unused streaming &amp; cloud trials draining $48/mo silently from your checking card.
              </div>
              <button type="button" class="bill-opt-btn" id="btn-opt-subs" style="background: rgba(255,170,0,0.15); border: 1px solid #ffaa00; color: #ffffff; font-size: 0.72rem; font-weight: 800; padding: 7px 12px; border-radius: 4px; cursor: pointer; width:100%;">
                ✂️ CANCEL GHOST SUBSCRIPTIONS (SAVE $48/MO)
              </button>
            </div>

          </div>

          <div id="level-3-feed" style="font-family: 'Share Tech Mono', monospace; font-size: 0.7rem; color: #8ce4a7; background: #010408; padding: 8px 12px; border-radius: 4px; border: 1px solid rgba(213,0,249,0.2);">
            ⟦ HOUSEHOLD OPTIMIZER ⟧ Every dollar cut here lowers your Level 01 monthly burn and expands your Financial Freedom Runway!
          </div>

        </div>


        <!-- ===================================================================
             LEVEL 04 DISPLAY CONTAINER: LIVE MASTER FREEDOM DASHBOARD
             =================================================================== -->
        <div class="level-content-pane" id="level-pane-4" style="display: none; background: rgba(3,12,22,0.9); border: 1px solid rgba(255,170,0,0.35); border-radius: 8px; padding: 20px; box-shadow: 0 0 25px rgba(255,170,0,0.08); margin-bottom: 25px;">
          
          <div style="display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid rgba(255,170,0,0.25); padding-bottom: 12px; margin-bottom: 16px; flex-wrap:wrap; gap:8px;">
            <div>
              <span style="background: #ffaa00; color: #02070f; font-weight: 900; font-size: 0.72rem; padding: 2px 8px; border-radius: 3px;">LEVEL 04 ARENA</span>
              <span style="color: #ffffff; font-weight: 800; font-size: 1.05rem; margin-left: 10px; letter-spacing: 1px;">MASTER REAL-WORLD HARMONY &amp; FREEDOM AUDIT</span>
            </div>
            <div style="font-size: 0.7rem; color: #00ff66; font-family: 'Share Tech Mono', monospace;">
              LIVE TELEMETRY: <span id="lvl4-rank-badge" style="font-weight: 800;">COMPUTING...</span>
            </div>
          </div>

          <div style="background: rgba(0,0,0,0.45); border: 1px solid rgba(0,255,102,0.3); border-radius: 6px; padding: 16px; margin-bottom: 16px; text-align: center;">
            <div style="font-size: 0.75rem; color: #8ce4a7; margin-bottom: 4px;">LIVE COMPUTED REAL-WORLD FREEDOM SCORE:</div>
            <div id="master-real-world-score" style="font-size: 2rem; font-weight: 900; color: #00ff66; font-family: 'Share Tech Mono', monospace; line-height: 1.1;">
              62.0% // BUILDING MOMENTUM
            </div>
            <div id="lvl4-checklist" style="display:grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap:8px; margin-top:14px; text-align:left; font-size:0.73rem;">
              <div id="chk-lvl-1" style="background:rgba(5,16,28,0.8); border:1px solid rgba(255,255,255,0.15); padding:8px 10px; border-radius:4px; color:#8ce4a7;">⬜ Level 01: Allocate Paycheck or Reduce Card Debt</div>
              <div id="chk-lvl-2" style="background:rgba(5,16,28,0.8); border:1px solid rgba(255,255,255,0.15); padding:8px 10px; border-radius:4px; color:#8ce4a7;">⬜ Level 02: Complete Weekly Deals Grocery Run</div>
              <div id="chk-lvl-3" style="background:rgba(5,16,28,0.8); border:1px solid rgba(255,255,255,0.15); padding:8px 10px; border-radius:4px; color:#8ce4a7;">⬜ Level 03: Optimize At Least 2 Household Bills</div>
              <div id="chk-lvl-4" style="background:rgba(5,16,28,0.8); border:1px solid rgba(255,255,255,0.15); padding:8px 10px; border-radius:4px; color:#8ce4a7;">⬜ Soul Equilibrium ≥ 85% Coherence</div>
            </div>
          </div>

          <div style="display: flex; justify-content: center; gap: 10px; flex-wrap:wrap;">
            <button type="button" id="btn-claim-freedom-bonus" style="background: #00ff66; color: #02070f; border: none; font-size: 0.78rem; font-weight: 900; padding: 10px 18px; border-radius: 4px; cursor: pointer; box-shadow: 0 0 16px rgba(0,255,102,0.35);">
              🏆 CLAIM SOVEREIGN FREEDOM BONUS (+$5,000 &amp; +20 KARMA TO MONOPOLY)
            </button>
          </div>
          <div id="lvl4-claim-status" style="text-align:center; margin-top:8px; font-family:'Share Tech Mono',monospace; font-size:0.72rem; color:#8ce4a7;">
            Complete errands in Levels 01–03 to raise your score and unlock maximum rewards!
          </div>

        </div>

      </div>


'''

pat_mono_lower = r'<!-- Current Location Badge -->[\s\S]*?(?=<!-- =+\s*PART 3: BONUS SHADERTOY WORLD-SHADING)'
m_ml = re.search(pat_mono_lower, home)
if not m_ml:
    raise RuntimeError("Could not find Monopoly lower + Soul + Real-World HTML block!")
home = home[:m_ml.start()] + NEW_MONOPOLY_LOWER_HTML + home[m_ml.end():]
print("1. Upgraded Monopoly Inspector, Dual-Screen Simulator, Soul Calculator, and Real-World Levels 01-04 HTML.")

# ---------------------------------------------------------------------------
# 2. Add Custom Texture Upload button to Bonus Shadertoy Studio Toolbar too
# ---------------------------------------------------------------------------
pat_bonus_toolbar = r'(<button type="button" id="btn-toggle-shader-code"[^>]*>)'
m_bt = re.search(pat_bonus_toolbar, home)
if m_bt and 'bonus-world-file' not in home:
    bonus_upload_btn = '''<label style="background:rgba(0,255,102,0.15); border:1px solid #00ff66; color:#00ff66; font-size:0.7rem; font-weight:800; padding:5px 10px; border-radius:4px; cursor:pointer; margin-right:6px; display:inline-block;">
                  <input type="file" id="bonus-world-file" accept="image/*" style="display:none;" />
                  <span>📁 WRAP CUSTOM PIC ON GLOBE</span>
                </label>
                <button type="button" id="btn-clear-bonus-pic" style="display:none; background:rgba(255,60,60,0.15); border:1px solid #ff5555; color:#ff6666; font-size:0.7rem; font-weight:800; padding:5px 8px; border-radius:4px; cursor:pointer; margin-right:6px;">
                  ✕ CLEAR PIC
                </button>
                '''
    home = home[:m_bt.start()] + bonus_upload_btn + home[m_bt.start():]
    print("2. Added Custom Picture Upload button to Bonus Shadertoy Studio.")

# ---------------------------------------------------------------------------
# 3. Replace Monopoly + Canvas + Dual-Screen + Soul + Bonus Studio + Real-World Levels JS Engines
# ---------------------------------------------------------------------------
NEW_ALL_GAMES_JS = '''    // =========================================================================
    // SPECTRUM MONOPOLY GAME ENGINE // DESIGNED & DEVELOPED BY LUM
    // UPGRADED: Working Deed Purchase/Finance/Co-Op/Upgrade, Clickable 12-Tile Inspector,
    // 16 Unique Moral Crossroads, Live Education & Spiritual Anchor, Shared GameBus!
    // =========================================================================
    window.LumbrosGameBus = window.LumbrosGameBus || {};

    (function initSpectrumMonopoly() {
      var turn = 1;
      var currentTileIdx = 3;
      var inspectedTileIdx = 3;
      var currentEventResolved = false;

      var playerState = {
        origin: 'working',
        cash: 1200,
        debt: 14500,
        cashFlow: 240,
        baseFlow: 240,
        credit: 680,
        karma: 72,
        aiTier: 'pro_tier',
        education: 'public_k12',
        spirit: 'church_faith',
        deeds: {}
      };

      var planetaryState = {
        env: 82,
        human: 76,
        res: 79
      };

      var tilesData = [
        { id: 1, name: '01. URBAN UNDERPASS', wl: '660nm Crimson', cost: 0, rent: 0, owner: 'PUBLIC COMMONS', buyable: false },
        { id: 2, name: '02. PUBLIC SCHOOL ZONE', wl: '630nm Coral', cost: 120000, rent: 950, owner: 'AVAILABLE', buyable: true },
        { id: 3, name: '03. WORKING-CLASS SUBURB', wl: '600nm Amber', cost: 240000, rent: 1800, owner: 'AVAILABLE', buyable: true },
        { id: 4, name: '04. RURAL SOIL & AQUIFER', wl: '580nm Gold', cost: 320000, rent: 2200, owner: 'AVAILABLE', buyable: true },
        { id: 5, name: '05. SUBURBAN MASTER-PLAN', wl: '560nm Lime', cost: 540000, rent: 3400, owner: 'AVAILABLE', buyable: true },
        { id: 6, name: '06. GREEN COMMONS ★', wl: '532nm Emerald Center', cost: 0, rent: 0, owner: 'COMMUNITY TRUST', buyable: false },
        { id: 7, name: '07. TECH INCUBATOR CORE', wl: '515nm Mint', cost: 850000, rent: 5200, owner: 'AVAILABLE', buyable: true },
        { id: 8, name: '08. WALL ST & CLEAR BANK', wl: '495nm Cyan', cost: 1600000, rent: 9800, owner: 'AVAILABLE', buyable: true },
        { id: 9, name: '09. OFFSHORE CLOUD HAVEN', wl: '470nm Cobalt', cost: 3200000, rent: 18000, owner: 'AVAILABLE', buyable: true },
        { id: 10, name: '10. POLITICAL CAPITOL', wl: '440nm Indigo', cost: 6500000, rent: 35000, owner: 'AVAILABLE', buyable: true },
        { id: 11, name: '11. DOOMSDAY BUNKER', wl: '420nm Violet', cost: 15000000, rent: 45000, owner: 'AVAILABLE', buyable: true },
        { id: 12, name: '12. GLOBAL SANCTUARY', wl: '410nm Magenta', cost: 0, rent: 0, owner: 'ALL HUMANS', buyable: false }
      ];

      var crossroadsDeck = {
        1: {
          headline: 'URBAN UNDERPASS // COMMUNITY MUTUAL AID',
          body: 'Winter frost hits Stratum 01. Families in the underpass need heated shelter kits and legal housing advocacy. Will you fund warm modular pods or ignore the crisis to hoard capital?',
          hon: { label: '✔ CHOICE A: FUND MODULAR SHELTER PODS (-$600 Cash, +10 Karma, +6% Humanity)', cash: -600, flow: 120, karma: 10, env: 2, human: 6, res: 2, credit: 12 },
          shad: { label: '⚠️ CHOICE B: MONETIZE PRIVATE SECURITY PATROL (+$8,500 Cash, -14 Karma, -7% Humanity)', cash: 8500, flow: 0, karma: -14, env: -2, human: -7, res: -1, credit: -5 }
        },
        2: {
          headline: 'PUBLIC SCHOOL ZONE // DIGITAL LITERACY FUNDING',
          body: 'The neighborhood K-12 STEM lab is losing funding for math & optical science kits. A corporate data broker offers you cash to install student tracking software.',
          hon: { label: '✔ CHOICE A: OPEN-SOURCE MATH & ART LAB (+$250/mo, +9 Karma, +5% Humanity)', cash: -500, flow: 250, karma: 9, env: 2, human: 5, res: 3, credit: 10 },
          shad: { label: '⚠️ CHOICE B: SELL STUDENT DATA LICENSE (+$18,000 Cash, -16 Karma, -8% Humanity)', cash: 18000, flow: 0, karma: -16, env: 0, human: -8, res: -2, credit: -8 }
        },
        3: {
          headline: 'WORKING-CLASS SUBURB // MULTIFAMILY AUCTION',
          body: 'A local multifamily building in Tile 03 is up for auction. Partner with neighborhood families for a cooperative land trust, or take a predatory loan to evict tenants and flip?',
          hon: { label: '✔ CHOICE A: COOPERATIVE LAND TRUST (+$320/mo, +8 Karma, +4% Humanity)', cash: 0, flow: 320, karma: 8, env: 2, human: 4, res: 2, credit: 14 },
          shad: { label: '⚠️ CHOICE B: EVICT & SHELL FLIP (+$38,000 Cash, -16 Karma, -6% Humanity)', cash: 38000, flow: -100, karma: -16, env: -3, human: -6, res: -2, credit: -10 }
        },
        4: {
          headline: 'RURAL SOIL & AQUIFER // DROUGHT CRISIS',
          body: 'Drought strikes Stratum 04. Aquifer water permits are scarce. Invest in community rainwater catchment & permaculture, or monopolize deep-well extraction at surge rates?',
          hon: { label: '✔ CHOICE A: REGENERATIVE AQUIFER CATCHMENT (+$260/mo, +7% Env, +5% Res)', cash: -1200, flow: 260, karma: 10, env: 7, human: 4, res: 5, credit: 8 },
          shad: { label: '⚠️ CHOICE B: MONOPOLIZE WATER RIGHTS (+$55,000 Cash, -12% Env, -10% Res)', cash: 55000, flow: 400, karma: -20, env: -12, human: -6, res: -10, credit: -5 }
        },
        5: {
          headline: 'SUBURBAN MASTER-PLAN // SOLAR MICROGRID',
          body: 'Homeowners ask to convert the subdivision to a shared 532nm solar microgrid. A utility lobbyist offers a lucrative consulting fee to block community solar.',
          hon: { label: '✔ CHOICE A: DEPLOY SHARED SOLAR MICROGRID (+$450/mo, +6% Env, +8 Karma)', cash: -2000, flow: 450, karma: 8, env: 6, human: 3, res: 5, credit: 15 },
          shad: { label: '⚠️ CHOICE B: ACCEPT LOBBYIST KICKBACK (+$42,000 Cash, -8% Env, -15 Karma)', cash: 42000, flow: 0, karma: -15, env: -8, human: -4, res: -5, credit: -8 }
        },
        6: {
          headline: 'GREEN COMMONS ★ (532nm) // HARMONIC SANCTUARY',
          body: 'You reached the 532nm Emerald Center! The community trust invites you to co-steward organic farms and debt-free artisan studios, restoring mind and planet.',
          hon: { label: '✔ CHOICE A: STEWARD GREEN COMMONS (+$350/mo, +12 Karma, +6% All Gauges)', cash: 1500, flow: 350, karma: 12, env: 6, human: 6, res: 6, credit: 18 },
          shad: { label: '⚠️ CHOICE B: COMMERCIALIZE PARKLAND (+$60,000 Cash, -22 Karma, -10% Env)', cash: 60000, flow: 200, karma: -22, env: -10, human: -8, res: -6, credit: -12 }
        },
        7: {
          headline: 'TECH INCUBATOR CORE // OPEN-SOURCE AI PROTOCOL',
          body: 'Your AI startup breaks through! Release open-source healthcare & budgeting tools for working families, or lock the API behind predatory surveillance subscriptions?',
          hon: { label: '✔ CHOICE A: OPEN-SOURCE PUBLIC AI (+$680/mo, +10 Karma, +6% Humanity)', cash: 5000, flow: 680, karma: 10, env: 2, human: 6, res: 4, credit: 20 },
          shad: { label: '⚠️ CHOICE B: SURVEILLANCE MONOPOLY (+$95,000 Cash, -18 Karma, -8% Humanity)', cash: 95000, flow: 900, karma: -18, env: -4, human: -8, res: -3, credit: 5 }
        },
        8: {
          headline: 'WALL ST & CLEAR BANK // FRACTIONAL MORTGAGE SYNDICATE',
          body: 'An investment desk offers access to high-yield mortgage bundles. Structure ethical low-APR credit union loans for local families, or buy predatory subprime default swaps?',
          hon: { label: '✔ CHOICE A: ETHICAL CREDIT UNION SYNDICATE (+$900/mo, +9 Karma, +25 Credit)', cash: 4000, flow: 900, karma: 9, env: 2, human: 5, res: 3, credit: 25 },
          shad: { label: '⚠️ CHOICE B: SUBPRIME PREDATORY SWAPS (+$140,000 Cash, -20 Karma, -9% Humanity)', cash: 140000, flow: 0, karma: -20, env: -3, human: -9, res: -5, credit: -15 }
        },
        9: {
          headline: 'OFFSHORE CLOUD HAVEN // SOVEREIGN TAX HARMONY',
          body: 'Tax attorneys show you a Cayman shell loophole to zero out local civic obligations. Pay transparent local civic taxes funding roads & nurses, or route through shell tiers?',
          hon: { label: '✔ CHOICE A: TRANSPARENT CIVIC CONTRIBUTION (+$600/mo, +11 Karma, +7% Humanity)', cash: -4000, flow: 600, karma: 11, env: 4, human: 7, res: 4, credit: 18 },
          shad: { label: '⚠️ CHOICE B: OFFSHORE SHELL ROUTING (+$185,000 Cash, -22 Karma, -10% Humanity)', cash: 185000, flow: 500, karma: -22, env: -4, human: -10, res: -6, credit: -10 }
        },
        10: {
          headline: 'POLITICAL CAPITOL // CLEAN WATER & HOUSING BILL',
          body: 'A pivotal vote reaches the Capitol floor on affordable family housing and clean river protections. Champion transparent civic reform, or trade favors for zoning monopolies?',
          hon: { label: '✔ CHOICE A: CHAMPION CLEAN HOUSING BILL (+$750/mo, +14 Karma, +8% Env)', cash: 0, flow: 750, karma: 14, env: 8, human: 8, res: 6, credit: 15 },
          shad: { label: '⚠️ CHOICE B: BACKROOM ZONING MONOPOLY (+$250,000 Cash, -25 Karma, -11% Env)', cash: 250000, flow: 1200, karma: -25, env: -11, human: -10, res: -8, credit: -12 }
        },
        11: {
          headline: 'DOOMSDAY BUNKER // ISOLATION VS SOLIDARITY',
          body: 'Billionaire dynasties invite you into a private underground vault while the surface neighborhood lacks clean clinics. Repurpose bunker tech into open disaster resilience?',
          hon: { label: '✔ CHOICE A: OPEN COMMUNITY RESILIENCE HUB (+$850/mo, +15 Karma, +9% Humanity)', cash: -8000, flow: 850, karma: 15, env: 7, human: 9, res: 8, credit: 16 },
          shad: { label: '⚠️ CHOICE B: HOARD PRIVATE BUNKER VAULT (+$320,000 Cash, -28 Karma, -12% Humanity)', cash: 320000, flow: 0, karma: -28, env: -8, human: -12, res: -10, credit: -15 }
        },
        12: {
          headline: 'GLOBAL SANCTUARY // PLANETARY EQUILIBRIUM ACCORD',
          body: 'Leaders from all 12 strata convene to synchronize global wealth with ecological survival. Pledge cooperative stewardship across every layer of the spectrum!',
          hon: { label: '✔ CHOICE A: SIGN 532nm PLANETARY ACCORD (+$1,200/mo, +15 Karma, +8% All)', cash: 10000, flow: 1200, karma: 15, env: 8, human: 8, res: 8, credit: 20 },
          shad: { label: '⚠️ CHOICE B: EXTRACT LAST RESOURCE SURGE (+$400,000 Cash, -30 Karma, -14% All)', cash: 400000, flow: 0, karma: -30, env: -14, human: -14, res: -14, credit: -20 }
        }
      };

      var activeEvent = crossroadsDeck[3];

      // DOM Elements
      var cashEl = document.getElementById('ledger-cash');
      var debtEl = document.getElementById('ledger-debt');
      var flowEl = document.getElementById('ledger-flow');
      var creditEl = document.getElementById('ledger-credit');
      var karmaFillEl = document.getElementById('ledger-karma-fill');
      var karmaTextEl = document.getElementById('ledger-karma-text');
      var curTileNameEl = document.getElementById('mono-current-tile-name');
      var turnCounterEl = document.getElementById('mono-turn-counter');
      var envValEl = document.getElementById('mono-env-val');
      var envFillEl = document.getElementById('mono-env-fill');
      var humanValEl = document.getElementById('mono-human-val');
      var humanFillEl = document.getElementById('mono-human-fill');
      var resValEl = document.getElementById('mono-res-val');
      var resFillEl = document.getElementById('mono-res-fill');
      var eventHeadlineEl = document.getElementById('event-headline');
      var eventBodyEl = document.getElementById('event-body');
      var logEntriesEl = document.getElementById('mono-log-entries');
      var dicePillEl = document.getElementById('mono-dice-pill');
      var deedsBadgeEl = document.getElementById('mono-deeds-badge');
      var inspectTitleEl = document.getElementById('mono-inspect-title');
      var inspectStatsEl = document.getElementById('mono-inspect-stats');
      var btnCoopBuy = document.getElementById('btn-mono-coop-buy');
      var btnUpgradeDeed = document.getElementById('btn-mono-upgrade-deed');
      var outcomeBarEl = document.getElementById('mono-choice-outcome-bar');
      var eventStateTagEl = document.getElementById('mono-event-state-tag');
      var honLabelEl = document.getElementById('choice-honorable-label');
      var shadLabelEl = document.getElementById('choice-shadow-label');
      var btnChoiceHon = document.getElementById('btn-choice-honorable');
      var btnChoiceShad = document.getElementById('btn-choice-shadow');
      var statusBannerEl = document.getElementById('mono-status-banner');
      var statusTitleEl = document.getElementById('mono-status-title');
      var statusDescEl = document.getElementById('mono-status-desc');

      function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

      function countOwnedDeeds() {
        var c = 0;
        for (var k in playerState.deeds) {
          if (playerState.deeds.hasOwnProperty(k)) c++;
        }
        return c;
      }

      function computeTotalCashFlow() {
        var flow = playerState.baseFlow;
        // AI Tier impact
        if (playerState.aiTier === 'pro_tier') flow += 140;
        else if (playerState.aiTier === 'swarm_tier') flow += 680;
        else if (playerState.aiTier === 'luddite') flow += 60;
        // Education bonus
        if (playerState.education === 'trade_apprentice') flow += 360;
        else if (playerState.education === 'private_elite') flow += 620;
        else if (playerState.education === 'self_taught_net') flow += 440;
        // Owned Deeds rent yield
        for (var k in playerState.deeds) {
          if (playerState.deeds.hasOwnProperty(k)) {
            var d = playerState.deeds[k];
            flow += d.rent;
          }
        }
        // Debt interest service (~0.75%/mo)
        var debtService = Math.round(playerState.debt * 0.006);
        flow -= debtService;
        // Sovereign Nomad saves overhead
        if (playerState.spirit === 'sovereign_nomad') flow += 220;
        else if (playerState.spirit === 'materialist') flow = Math.round(flow * 1.15);
        return flow;
      }

      function updateInspectorUI(tileId) {
        inspectedTileIdx = tileId;
        var tile = tilesData[tileId - 1];
        if (!tile) return;

        for (var i = 1; i <= 12; i++) {
          var tEl = document.querySelector('.board-tile[data-tile="' + i + '"]');
          if (tEl) {
            if (i === inspectedTileIdx) tEl.classList.add('tile-selected-inspect');
            else tEl.classList.remove('tile-selected-inspect');
          }
        }

        var owned = playerState.deeds[tileId];
        if (inspectTitleEl) {
          inspectTitleEl.textContent = tile.name + ' // ' + tile.wl.toUpperCase() + (owned ? ' [OWNED ★ LVL ' + owned.level + ']' : '');
        }

        if (inspectStatsEl) {
          if (!tile.buyable) {
            inspectStatsEl.textContent = 'Public Planetary Sanctuary (' + tile.owner + ') • Landing here restores Karma & Equilibrium!';
          } else if (owned) {
            var upgCost = Math.max(2500, Math.round(tile.cost * 0.04));
            inspectStatsEl.textContent = 'OWNED (' + owned.mode + ') • Level ' + owned.level + ' • Rent Yield: +$' + owned.rent.toLocaleString() + '/mo • Eco-Upgrade: $' + upgCost.toLocaleString();
          } else {
            var down10 = Math.round(tile.cost * 0.10);
            var coop5 = Math.round(tile.cost * 0.05);
            inspectStatsEl.textContent = 'Price: $' + tile.cost.toLocaleString() + ' • 10% Mortgage Down: $' + down10.toLocaleString() + ' • 5% Co-Op Entry: $' + coop5.toLocaleString() + ' • Yield: +$' + tile.rent.toLocaleString() + '/mo';
          }
        }

        if (btnCoopBuy) {
          btnCoopBuy.style.display = (tile.buyable ? (!owned ? 'inline-block' : 'none') : 'none');
        }
        if (btnUpgradeDeed) {
          btnUpgradeDeed.style.display = (owned ? (owned.level < 3 ? 'inline-block' : 'none') : 'none');
        }
      }

      function updateLedgerUI() {
        playerState.cashFlow = computeTotalCashFlow();

        if (cashEl) cashEl.textContent = '$' + Math.round(playerState.cash).toLocaleString();
        if (debtEl) debtEl.textContent = (playerState.debt > 0 ? '-$' : '$') + Math.round(Math.abs(playerState.debt)).toLocaleString();
        if (flowEl) {
          flowEl.textContent = (playerState.cashFlow >= 0 ? '+$' : '-$') + Math.round(Math.abs(playerState.cashFlow)).toLocaleString() + '/mo';
          flowEl.className = 'ledger-val ' + (playerState.cashFlow >= 0 ? 'positive' : 'negative');
        }
        if (creditEl) creditEl.textContent = playerState.credit + (playerState.credit >= 740 ? ' (Excellent)' : (playerState.credit >= 660 ? ' (Good)' : ' (Building)'));
        if (karmaFillEl) karmaFillEl.style.width = playerState.karma + '%';
        if (karmaTextEl) karmaTextEl.textContent = playerState.karma + '% ALIGNED WITH 532nm ORDER';

        if (envValEl) envValEl.textContent = planetaryState.env + '%';
        if (envFillEl) envFillEl.style.width = planetaryState.env + '%';
        if (humanValEl) humanValEl.textContent = planetaryState.human + '%';
        if (humanFillEl) humanFillEl.style.width = planetaryState.human + '%';
        if (resValEl) resValEl.textContent = planetaryState.res + '%';
        if (resFillEl) resFillEl.style.width = planetaryState.res + '%';

        if (deedsBadgeEl) deedsBadgeEl.textContent = 'DEEDS OWNED: ' + countOwnedDeeds() + ' / 9';

        var activeTile = tilesData[currentTileIdx - 1];
        if (curTileNameEl) if (activeTile) {
          curTileNameEl.textContent = 'TILE ' + activeTile.name;
        }

        for (var i = 1; i <= 12; i++) {
          var tEl = document.querySelector('.board-tile[data-tile="' + i + '"]');
          var ownerEl = document.getElementById('tile-owner-' + i);
          var owned = playerState.deeds[i];
          if (tEl) {
            if (i === currentTileIdx) tEl.classList.add('active-location');
            else tEl.classList.remove('active-location');
            if (owned) tEl.classList.add('tile-owned');
            else tEl.classList.remove('tile-owned');
          }
          if (ownerEl) {
            if (owned) {
              ownerEl.textContent = 'OWNED ★ LVL ' + owned.level;
              ownerEl.style.color = '#00ff66';
            } else {
              ownerEl.textContent = tilesData[i - 1].owner;
              ownerEl.style.color = '';
            }
          }
        }

        updateInspectorUI(inspectedTileIdx);
        checkEndgameState();
      }

      function checkEndgameState() {
        if (!statusBannerEl) return;
        var ownedCount = countOwnedDeeds();
        var planetAvg = (planetaryState.env + planetaryState.human + planetaryState.res) / 3;
        if (ownedCount >= 3) {
          if (playerState.karma >= 85) {
            if (planetAvg >= 82) {
              statusBannerEl.style.display = 'flex';
              statusBannerEl.style.borderColor = '#00ff66';
              statusBannerEl.style.background = 'rgba(0,255,102,0.16)';
              if (statusTitleEl) statusTitleEl.textContent = '🏆 VICTORY: 532nm PLANETARY COMMONS EQUILIBRIUM!';
              if (statusDescEl) statusDescEl.textContent = 'You hold ' + ownedCount + ' cooperative deeds, ' + playerState.karma + '% Karma, and ' + Math.round(planetAvg) + '% planetary health!';
              return;
            }
          }
        }
        if (planetaryState.env <= 20 || planetaryState.human <= 20 || planetaryState.res <= 20) {
          statusBannerEl.style.display = 'flex';
          statusBannerEl.style.borderColor = '#ff5555';
          statusBannerEl.style.background = 'rgba(255,60,60,0.16)';
          if (statusTitleEl) {
            statusTitleEl.textContent = '⚠️ PLANETARY CRISIS WARNING: ECOSYSTEM CRITICAL!';
            statusTitleEl.style.color = '#ff6b6b';
          }
          if (statusDescEl) statusDescEl.textContent = 'Shadow speculation depleted planetary reserves. Donate Restitution to the 532nm Green Commons immediately!';
        } else {
          statusBannerEl.style.display = 'none';
        }
      }

      function addLog(msg) {
        if (!logEntriesEl) return;
        var div = document.createElement('div');
        div.className = 'log-entry';
        div.textContent = '⟦ YR ' + turn + ' ⟧ ' + msg;
        logEntriesEl.insertBefore(div, logEntriesEl.firstChild);
        while (logEntriesEl.children.length > 24) {
          logEntriesEl.removeChild(logEntriesEl.lastChild);
        }
      }

      function loadCrossroadsForTile(tileNum) {
        var ev = crossroadsDeck[tileNum] || crossroadsDeck[3];
        activeEvent = ev;
        currentEventResolved = false;

        if (eventHeadlineEl) eventHeadlineEl.textContent = 'YEAR ' + turn + ' // ' + ev.headline;
        if (eventBodyEl) eventBodyEl.textContent = ev.body;
        if (honLabelEl) honLabelEl.textContent = ev.hon.label;
        if (shadLabelEl) shadLabelEl.textContent = ev.shad.label;
        if (outcomeBarEl) outcomeBarEl.style.display = 'none';
        if (eventStateTagEl) {
          eventStateTagEl.textContent = 'DECISION ACTIVE';
          eventStateTagEl.style.color = '#00ff66';
        }
        if (btnChoiceHon) { btnChoiceHon.disabled = false; btnChoiceHon.style.opacity = '1'; }
        if (btnChoiceShad) { btnChoiceShad.disabled = false; btnChoiceShad.style.opacity = '1'; }
      }

      function applyChoiceOutcome(choiceObj, isHonorable) {
        if (currentEventResolved) {
          addLog('This crossroads is already resolved. Roll dice or click DRAW MORAL CROSSROADS for a new dilemma!');
          return;
        }
        currentEventResolved = true;

        playerState.cash = Math.max(0, playerState.cash + choiceObj.cash);
        playerState.baseFlow += choiceObj.flow;
        playerState.karma = clamp(playerState.karma + choiceObj.karma, 5, 100);
        playerState.credit = clamp(playerState.credit + choiceObj.credit, 480, 850);
        planetaryState.env = clamp(planetaryState.env + choiceObj.env, 10, 100);
        planetaryState.human = clamp(planetaryState.human + choiceObj.human, 10, 100);
        planetaryState.res = clamp(planetaryState.res + choiceObj.res, 10, 100);

        if (btnChoiceHon) { btnChoiceHon.disabled = true; btnChoiceHon.style.opacity = '0.55'; }
        if (btnChoiceShad) { btnChoiceShad.disabled = true; btnChoiceShad.style.opacity = '0.55'; }
        if (eventStateTagEl) {
          eventStateTagEl.textContent = isHonorable ? '✔ HONORABLE LOCKED' : '⚠️ SHADOW LOCKED';
          eventStateTagEl.style.color = isHonorable ? '#00ff66' : '#ffaa00';
        }

        if (outcomeBarEl) {
          var chips = '';
          if (choiceObj.cash !== 0) chips += '<span class="delta-chip ' + (choiceObj.cash > 0 ? 'pos' : 'neg') + '">' + (choiceObj.cash > 0 ? '+$' : '-$') + Math.abs(choiceObj.cash).toLocaleString() + ' CASH</span>';
          if (choiceObj.flow !== 0) chips += '<span class="delta-chip ' + (choiceObj.flow > 0 ? 'pos' : 'neg') + '">' + (choiceObj.flow > 0 ? '+$' : '-$') + Math.abs(choiceObj.flow) + '/mo</span>';
          if (choiceObj.karma !== 0) chips += '<span class="delta-chip ' + (choiceObj.karma > 0 ? 'pos' : 'neg') + '">' + (choiceObj.karma > 0 ? '+' : '') + choiceObj.karma + ' KARMA</span>';
          if (choiceObj.human !== 0) chips += '<span class="delta-chip ' + (choiceObj.human > 0 ? 'pos' : 'neg') + '">' + (choiceObj.human > 0 ? '+' : '') + choiceObj.human + '% HUMANITY</span>';
          if (choiceObj.env !== 0) chips += '<span class="delta-chip ' + (choiceObj.env > 0 ? 'pos' : 'neg') + '">' + (choiceObj.env > 0 ? '+' : '') + choiceObj.env + '% ENV</span>';
          outcomeBarEl.innerHTML = '<div>' + chips + '</div><div style="margin-top:4px;">Decision logged to planetary timeline. Roll dice or draw a new crossroads to continue!</div>';
          outcomeBarEl.style.display = 'block';
        }

        addLog((isHonorable ? 'HONORABLE: ' : 'SHADOW: ') + activeEvent.headline + ' resolved.');
        if (window.adjustSoulCalculator) {
          if (isHonorable) window.adjustSoulCalculator(4, 2, 6, 5);
          else window.adjustSoulCalculator(-3, -3, -8, -4);
        }
        updateLedgerUI();
      }

      // Clickable 12-Tile Board Inspection
      var allBoardTiles = document.querySelectorAll('.board-tile[data-tile]');
      allBoardTiles.forEach(function(tileEl) {
        tileEl.addEventListener('click', function() {
          var tNum = parseInt(tileEl.getAttribute('data-tile'), 10);
          updateInspectorUI(tNum);
          if (window.syncMonopolyTokenPosition) {
            window.syncMonopolyTokenPosition(tNum);
          }
        });
      });

      // Roll Dice Button (with animation!)
      var rollBtn = document.getElementById('btn-mono-roll');
      if (rollBtn) {
        rollBtn.addEventListener('click', function() {
          var roll = Math.floor(Math.random() * 6) + 1;
          currentTileIdx = ((currentTileIdx - 1 + roll) % 12) + 1;
          inspectedTileIdx = currentTileIdx;
          turn++;
          if (turnCounterEl) turnCounterEl.textContent = 'YEAR ' + turn;

          if (dicePillEl) {
            dicePillEl.classList.remove('rolling');
            void dicePillEl.offsetWidth;
            dicePillEl.classList.add('rolling');
            dicePillEl.textContent = '🎲 ROLLED [' + roll + '] → TILE ' + (currentTileIdx < 10 ? '0' : '') + currentTileIdx;
          }

          // Collect net annual cash flow (3x monthly net per turn)
          var turnIncome = Math.round(computeTotalCashFlow() * 3);
          playerState.cash = Math.max(0, playerState.cash + turnIncome);

          // Passive Spirit Anchor traits
          if (playerState.spirit === 'eco_steward') {
            planetaryState.env = clamp(planetaryState.env + 2, 10, 100);
          } else if (playerState.spirit === 'church_faith') {
            playerState.karma = clamp(playerState.karma + 2, 5, 100);
          } else if (playerState.spirit === 'materialist') {
            planetaryState.human = clamp(planetaryState.human - 2, 10, 100);
          } else {
            planetaryState.env = clamp(planetaryState.env - 1, 10, 100);
          }

          // Green Commons & Sanctuary automatic bonus
          if (currentTileIdx === 6 || currentTileIdx === 12) {
            playerState.karma = clamp(playerState.karma + 6, 5, 100);
            planetaryState.env = clamp(planetaryState.env + 3, 10, 100);
            planetaryState.human = clamp(planetaryState.human + 3, 10, 100);
          }

          addLog('Rolled [' + roll + '] → Landed on ' + tilesData[currentTileIdx - 1].name + '. Net flow: ' + (turnIncome >= 0 ? '+$' : '-$') + Math.abs(turnIncome).toLocaleString());
          loadCrossroadsForTile(currentTileIdx);
          updateLedgerUI();
          if (window.syncMonopolyTokenPosition) {
            window.syncMonopolyTokenPosition(currentTileIdx);
          }
        });
      }

      // WORKING ACQUIRE / FINANCE REAL ESTATE DEED BUTTON!
      var buyBtn = document.getElementById('btn-mono-buy');
      if (buyBtn) {
        buyBtn.addEventListener('click', function() {
          var targetId = inspectedTileIdx;
          var tile = tilesData[targetId - 1];
          if (!tile) return;

          if (!tile.buyable) {
            addLog(tile.name + ' is a Public Commons Sanctuary — cannot be privatized! Click any numbered real estate tile (02-05, 07-11) to acquire.');
            return;
          }
          if (playerState.deeds[targetId]) {
            addLog('You already own ' + tile.name + '! Use the UPGRADE TO 532nm ECO-TRUST button in the Tile Inspector to increase yield.');
            return;
          }

          var down10 = Math.round(tile.cost * 0.10);
          if (playerState.cash >= tile.cost) {
            playerState.cash -= tile.cost;
            playerState.deeds[targetId] = { level: 1, rent: tile.rent, mode: 'CASH DEED' };
            playerState.credit = clamp(playerState.credit + 15, 480, 850);
            addLog('🏢 ACQUIRED OUTRIGHT: Bought ' + tile.name + ' for $' + tile.cost.toLocaleString() + '! Monthly Rent +$' + tile.rent.toLocaleString() + '/mo.');
          } else if (playerState.cash >= down10) {
            var mortgageLoan = tile.cost - down10;
            playerState.cash -= down10;
            playerState.debt += mortgageLoan;
            playerState.deeds[targetId] = { level: 1, rent: tile.rent, mode: 'MORTGAGE 10%' };
            playerState.credit = clamp(playerState.credit + 8, 480, 850);
            addLog('🏦 FINANCED DEED (10% DOWN): Put $' + down10.toLocaleString() + ' down on ' + tile.name + '! Monthly Rent +$' + tile.rent.toLocaleString() + '/mo.');
          } else {
            var coop5 = Math.round(tile.cost * 0.05);
            addLog('⚠️ Need $' + down10.toLocaleString() + ' (10% down) to mortgage ' + tile.name + ' (or $' + coop5.toLocaleString() + ' for a 5% Co-Op Share). Keep rolling or claim Level 04 / Ocular bonuses!');
            return;
          }
          updateLedgerUI();
        });
      }

      // WORKING CO-OP SHARE (5% ENTRY) BUTTON!
      if (btnCoopBuy) {
        btnCoopBuy.addEventListener('click', function() {
          var targetId = inspectedTileIdx;
          var tile = tilesData[targetId - 1];
          if (!tile) return;
          if (!tile.buyable) return;
          if (playerState.deeds[targetId]) return;

          var coopCost = Math.round(tile.cost * 0.05);
          if (playerState.cash < coopCost) {
            addLog('⚠️ Need $' + coopCost.toLocaleString() + ' cash for a 5% Community Co-Op Share in ' + tile.name + '.');
            return;
          }
          var coopRent = Math.round(tile.rent * 0.55);
          playerState.cash -= coopCost;
          playerState.deeds[targetId] = { level: 1, rent: coopRent, mode: 'CO-OP TRUST' };
          playerState.karma = clamp(playerState.karma + 6, 5, 100);
          planetaryState.human = clamp(planetaryState.human + 3, 10, 100);
          addLog('🤝 CO-OP LAND TRUST: Joined ' + tile.name + ' for $' + coopCost.toLocaleString() + '! +$' + coopRent.toLocaleString() + '/mo, +6 Karma, +3% Humanity.');
          updateLedgerUI();
        });
      }

      // WORKING UPGRADE DEED TO 532nm ECO-TRUST BUTTON!
      if (btnUpgradeDeed) {
        btnUpgradeDeed.addEventListener('click', function() {
          var targetId = inspectedTileIdx;
          var tile = tilesData[targetId - 1];
          var owned = playerState.deeds[targetId];
          if (!tile) return;
          if (!owned) return;
          if (owned.level >= 3) return;

          var upgCost = Math.max(2500, Math.round(tile.cost * 0.04));
          if (playerState.cash < upgCost) {
            addLog('⚠️ Need $' + upgCost.toLocaleString() + ' to install 532nm Eco-Solar Trust upgrades on ' + tile.name + '.');
            return;
          }
          playerState.cash -= upgCost;
          owned.level++;
          owned.rent = Math.round(owned.rent * 1.45);
          playerState.karma = clamp(playerState.karma + 5, 5, 100);
          planetaryState.env = clamp(planetaryState.env + 4, 10, 100);
          planetaryState.human = clamp(planetaryState.human + 3, 10, 100);
          addLog('⬆️ UPGRADED ' + tile.name + ' to LVL ' + owned.level + ' Eco-Solar Trust! Rent now +$' + owned.rent.toLocaleString() + '/mo, +4% Env.');
          updateLedgerUI();
        });
      }

      // WORKING DRAW MORAL CROSSROADS BUTTON!
      var moralBtn = document.getElementById('btn-mono-moral-choice');
      if (moralBtn) {
        moralBtn.addEventListener('click', function() {
          var randTile = Math.floor(Math.random() * 12) + 1;
          loadCrossroadsForTile(randTile);
          addLog('⚖️ Drew fresh Moral Crossroads from Stratum ' + (randTile < 10 ? '0' : '') + randTile + '.');
        });
      }

      if (btnChoiceHon) {
        btnChoiceHon.addEventListener('click', function() { applyChoiceOutcome(activeEvent.hon, true); });
      }
      if (btnChoiceShad) {
        btnChoiceShad.addEventListener('click', function() { applyChoiceOutcome(activeEvent.shad, false); });
      }

      // Restitution Action
      var restBtn = document.getElementById('btn-mono-restitution');
      if (restBtn) {
        restBtn.addEventListener('click', function() {
          if (playerState.cash >= 2500) {
            playerState.cash -= 2500;
            playerState.karma = clamp(playerState.karma + 12, 5, 100);
            planetaryState.human = clamp(planetaryState.human + 5, 10, 100);
            planetaryState.env = clamp(planetaryState.env + 5, 10, 100);
            planetaryState.res = clamp(planetaryState.res + 4, 10, 100);
            addLog('🕊️ RESTITUTION: Contributed $2,500 to 532nm Green Commons. +12 Karma, +5% Env & Humanity!');
          } else {
            playerState.karma = clamp(playerState.karma + 6, 5, 100);
            planetaryState.human = clamp(planetaryState.human + 2, 10, 100);
            planetaryState.env = clamp(planetaryState.env + 2, 10, 100);
            addLog('🕊️ VOLUNTEER SERVICE: Dedicated hands-on community soil & school stewardship. +6 Karma!');
          }
          updateLedgerUI();
        });
      }

      // Origin Selector Buttons
      var originBtns = document.querySelectorAll('.origin-btn');
      originBtns.forEach(function(btn) {
        btn.addEventListener('click', function() {
          originBtns.forEach(function(b) { b.classList.remove('active'); });
          btn.classList.add('active');
          var origin = btn.getAttribute('data-origin');
          playerState.origin = origin;
          playerState.deeds = {};

          if (origin === 'unhoused') {
            playerState.cash = 150; playerState.debt = 0; playerState.baseFlow = 90; playerState.credit = 540;
            currentTileIdx = 1;
          } else if (origin === 'working') {
            playerState.cash = 1200; playerState.debt = 14500; playerState.baseFlow = 240; playerState.credit = 680;
            currentTileIdx = 3;
          } else if (origin === 'adopted') {
            playerState.cash = 4500; playerState.debt = 6000; playerState.baseFlow = 420; playerState.credit = 710;
            currentTileIdx = 2;
          } else if (origin === 'middle') {
            playerState.cash = 28000; playerState.debt = 45000; playerState.baseFlow = 850; playerState.credit = 740;
            currentTileIdx = 5;
          } else if (origin === 'bunker') {
            playerState.cash = 2500000; playerState.debt = 0; playerState.baseFlow = 18000; playerState.credit = 820;
            currentTileIdx = 11;
          }
          inspectedTileIdx = currentTileIdx;
          addLog('Assumed identity: ' + origin.toUpperCase() + '. Starting at ' + tilesData[currentTileIdx - 1].name);
          loadCrossroadsForTile(currentTileIdx);
          updateLedgerUI();
          if (window.syncMonopolyTokenPosition) window.syncMonopolyTokenPosition(currentTileIdx);
        });
      });

      // WORKING EDUCATION PATHWAY SELECTOR!
      var eduSelect = document.getElementById('mono-education-select');
      if (eduSelect) {
        eduSelect.addEventListener('change', function() {
          playerState.education = eduSelect.value;
          if (playerState.education === 'private_elite') {
            playerState.debt += 25000;
            playerState.credit = clamp(playerState.credit + 25, 480, 850);
            addLog('🎓 Education: Elite Private Prep (+$620/mo earning power, +25 Credit, +$25K tuition leverage).');
          } else if (playerState.education === 'trade_apprentice') {
            addLog('🔧 Education: Vocational Trade Mastery (+$360/mo skilled flow, zero tuition debt!).');
          } else if (playerState.education === 'self_taught_net') {
            addLog('💻 Education: Self-Taught Open Net Hacker (+$440/mo digital sovereignty!).');
          } else {
            addLog('🏫 Education: Public K-12 Grit (Balanced community foundation, zero debt).');
          }
          updateLedgerUI();
        });
      }

      // WORKING SPIRITUAL ANCHOR SELECTOR!
      var spiritSelect = document.getElementById('mono-spirit-select');
      if (spiritSelect) {
        spiritSelect.addEventListener('change', function() {
          playerState.spirit = spiritSelect.value;
          if (playerState.spirit === 'church_faith') addLog('⛪ Anchor: Spiritual Fellowship (+2 Karma passively each year).');
          else if (playerState.spirit === 'eco_steward') addLog('🌿 Anchor: Ecological Custodian (+2% Environment passively each year).');
          else if (playerState.spirit === 'materialist') addLog('💼 Anchor: Materialist Maximizer (+15% cashflow multiplier, -2% Humanity/yr).');
          else if (playerState.spirit === 'sovereign_nomad') addLog('🧭 Anchor: Sovereign Nomad (+$220/mo saved overhead).');
          updateLedgerUI();
        });
      }

      // AI Selector
      var aiSelect = document.getElementById('mono-ai-select');
      if (aiSelect) {
        aiSelect.addEventListener('change', function() {
          playerState.aiTier = aiSelect.value;
          addLog('🤖 AI Tier switched to: ' + playerState.aiTier.replace('_', ' ').toUpperCase() + '. Monthly leverage updated.');
          updateLedgerUI();
        });
      }

      // Randomize Destiny Button
      var randBtn = document.getElementById('btn-mono-randomize');
      if (randBtn) {
        randBtn.addEventListener('click', function() {
          var origins = ['unhoused', 'working', 'adopted', 'middle', 'bunker'];
          var randOrigin = origins[Math.floor(Math.random() * origins.length)];
          var btn = document.querySelector('.origin-btn[data-origin="' + randOrigin + '"]');
          if (btn) btn.click();
        });
      }

      var newCycleBtn = document.getElementById('btn-mono-new-cycle');
      if (newCycleBtn) {
        newCycleBtn.addEventListener('click', function() {
          turn = 1;
          planetaryState.env = 82; planetaryState.human = 76; planetaryState.res = 79;
          playerState.karma = 72;
          if (turnCounterEl) turnCounterEl.textContent = 'YEAR 1';
          var workBtn = document.querySelector('.origin-btn[data-origin="working"]');
          if (workBtn) workBtn.click();
        });
      }

      // Expose cross-game bonus hook on LumbrosGameBus
      window.LumbrosGameBus.grantMonopolyBonus = function(cashAdd, karmaAdd, reason) {
        playerState.cash += (cashAdd || 0);
        playerState.karma = clamp(playerState.karma + (karmaAdd || 0), 5, 100);
        addLog('🏆 CROSS-GAME REWARD (' + reason + '): +$' + Math.round(cashAdd || 0).toLocaleString() + ' & +' + (karmaAdd || 0) + '% Karma!');
        updateLedgerUI();
      };

      loadCrossroadsForTile(3);
      updateLedgerUI();
    })();
    // =========================================================================

    // =========================================================================
    // SPECTRUM MONOPOLY: 2-D INFINITE BOX & 3-D ROTATING SPHERICAL CANVAS ENGINE
    // UPGRADED: High-DPI setTransform fix, Interactive 3D Sphere Drag Tilt/Spin, Shockwaves
    // =========================================================================
    (function initMonoSpectrumCanvas() {
      var canvas = document.getElementById('mono-spectrum-canvas');
      if (!canvas) return;
      var ctx = canvas.getContext('2d');
      if (!ctx) return;

      var spectrumLayers = [
        { name: 'Stratum 01 // Underpass', wl: '660nm', hex: '#ff1744', rgb: [255, 23, 68] },
        { name: 'Stratum 02 // School Zone', wl: '630nm', hex: '#ff5722', rgb: [255, 87, 34] },
        { name: 'Stratum 03 // Suburb', wl: '600nm', hex: '#ff9100', rgb: [255, 145, 0] },
        { name: 'Stratum 04 // Soil & Aquifer', wl: '580nm', hex: '#ffc400', rgb: [255, 196, 0] },
        { name: 'Stratum 05 // Master-Plan', wl: '560nm', hex: '#c6ff00', rgb: [198, 255, 0] },
        { name: 'Stratum 06 // GREEN COMMONS ★', wl: '532nm', hex: '#00ff66', rgb: [0, 255, 102] },
        { name: 'Stratum 07 // Tech Incubator', wl: '515nm', hex: '#00e676', rgb: [0, 230, 118] },
        { name: 'Stratum 08 // Wall St Core', wl: '495nm', hex: '#00e5ff', rgb: [0, 229, 255] },
        { name: 'Stratum 09 // Cloud Haven', wl: '470nm', hex: '#2979ff', rgb: [41, 121, 255] },
        { name: 'Stratum 10 // Capitol', wl: '440nm', hex: '#651fff', rgb: [101, 31, 255] },
        { name: 'Stratum 11 // Bunker', wl: '420nm', hex: '#d500f9', rgb: [213, 0, 249] },
        { name: 'Stratum 12 // Sanctuary', wl: '410nm', hex: '#ff4081', rgb: [255, 64, 129] }
      ];

      var numPoints = 121;
      var spherePoints = [];
      var phi = Math.PI * (3 - Math.sqrt(5));
      for (var i = 0; i < numPoints; i++) {
        var y = 1 - (i / (numPoints - 1)) * 2;
        var radius = Math.sqrt(Math.max(0, 1 - y * y));
        var theta = phi * i;
        var layerIdx = Math.floor(((y + 1) / 2) * 11.99);
        spherePoints.push({ x: Math.cos(theta) * radius, y: y, z: Math.sin(theta) * radius, layerIdx: layerIdx, trail: [] });
      }

      var currentMode = '2d';
      var currentTool = 'brush';
      var selectedStamp = 'commons';
      var trailHueStrength = 0.8;
      var orbitSpeed = 0.008;
      var sphereRotation = 0;
      var sphereTilt = 0.25;
      var isPointerDown = false;
      var lastPx = 0, lastPy = 0;
      var userStrokes = [];
      var placedObjects = [];
      var shockwaves = [];
      var logicalW = 900;
      var logicalH = 420;

      var playerToken = { currentTile: 3, x: 250, y: 210, targetX: 250, targetY: 210, trail: [] };

      function resizeCanvas() {
        var rect = canvas.getBoundingClientRect();
        var w = Math.max(300, Math.floor(rect.width || 900));
        var dpr = Math.min(2, window.devicePixelRatio || 1);
        logicalW = w;
        logicalH = 420;
        canvas.width = Math.floor(w * dpr);
        canvas.height = Math.floor(logicalH * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      }
      resizeCanvas();
      window.addEventListener('resize', resizeCanvas);

      var btn2d = document.getElementById('btn-view-2d');
      var btn3d = document.getElementById('btn-view-3d');
      var btnDual = document.getElementById('btn-view-dual');

      function setActiveModeBtn(activeBtn) {
        var btns = [btn2d, btn3d, btnDual];
        for (var b = 0; b < btns.length; b++) {
          if (btns[b]) {
            btns[b].style.background = 'rgba(0,255,102,0.1)';
            btns[b].style.borderColor = 'rgba(0,255,102,0.3)';
          }
        }
        if (activeBtn) {
          activeBtn.style.background = 'rgba(0,255,102,0.3)';
          activeBtn.style.borderColor = '#00ff66';
        }
      }

      if (btn2d) btn2d.addEventListener('click', function() { currentMode = '2d'; setActiveModeBtn(btn2d); });
      if (btn3d) btn3d.addEventListener('click', function() { currentMode = '3d'; setActiveModeBtn(btn3d); });
      if (btnDual) btnDual.addEventListener('click', function() { currentMode = 'dual'; setActiveModeBtn(btnDual); });

      var btnBrush = document.getElementById('btn-tool-brush');
      var btnStamp = document.getElementById('btn-tool-stamp');
      var selStamp = document.getElementById('select-stamp-type');

      if (btnBrush) btnBrush.addEventListener('click', function() {
        currentTool = 'brush';
        btnBrush.style.background = 'rgba(0,255,102,0.25)'; btnBrush.style.borderColor = '#00ff66';
        if (btnStamp) { btnStamp.style.background = 'rgba(0,229,255,0.1)'; btnStamp.style.borderColor = 'rgba(0,229,255,0.3)'; }
      });
      if (btnStamp) btnStamp.addEventListener('click', function() {
        currentTool = 'stamp';
        btnStamp.style.background = 'rgba(0,229,255,0.25)'; btnStamp.style.borderColor = '#00e5ff';
        if (btnBrush) { btnBrush.style.background = 'rgba(0,255,102,0.1)'; btnBrush.style.borderColor = 'rgba(0,255,102,0.3)'; }
      });
      if (selStamp) selStamp.addEventListener('change', function() { selectedStamp = selStamp.value; });

      var sliderTrail = document.getElementById('slider-trail-hue');
      if (sliderTrail) sliderTrail.addEventListener('input', function() { trailHueStrength = parseFloat(sliderTrail.value) / 10; });

      var sliderOrbit = document.getElementById('slider-orbit-speed');
      if (sliderOrbit) sliderOrbit.addEventListener('input', function() { orbitSpeed = (parseFloat(sliderOrbit.value) / 10) * 0.02; });

      var btnClear = document.getElementById('btn-clear-canvas-trails');
      if (btnClear) btnClear.addEventListener('click', function() {
        userStrokes = []; placedObjects = []; shockwaves = []; playerToken.trail = [];
        for (var p = 0; p < spherePoints.length; p++) spherePoints[p].trail = [];
      });

      function getCanvasPos(evt) {
        var rect = canvas.getBoundingClientRect();
        return { x: evt.clientX - rect.left, y: evt.clientY - rect.top };
      }

      canvas.addEventListener('pointerdown', function(e) {
        isPointerDown = true;
        var pos = getCanvasPos(e);
        lastPx = pos.x; lastPy = pos.y;
        if (currentTool === 'stamp') {
          addPlacedObject(pos.x, pos.y, selectedStamp);
        } else {
          addUserStroke(pos.x, pos.y);
        }
      });

      canvas.addEventListener('pointermove', function(e) {
        var pos = getCanvasPos(e);
        updateTelemetry(pos.x, pos.y);
        if (isPointerDown) {
          var dx = pos.x - lastPx;
          var dy = pos.y - lastPy;
          lastPx = pos.x; lastPy = pos.y;
          var in3DZone = (currentMode === '3d') || (currentMode === 'dual' ? (pos.x > logicalW * 0.5) : false);
          if (in3DZone) {
            sphereRotation += dx * 0.012;
            sphereTilt = Math.max(-1.2, Math.min(1.2, sphereTilt + dy * 0.01));
          }
          if (currentTool === 'brush') addUserStroke(pos.x, pos.y);
        }
      });

      window.addEventListener('pointerup', function() { isPointerDown = false; });

      function updateTelemetry(x, y) {
        var layerIdx = Math.floor((x / Math.max(1, logicalW)) * 12);
        if (layerIdx < 0) layerIdx = 0;
        if (layerIdx > 11) layerIdx = 11;
        var layer = spectrumLayers[layerIdx];
        var hudEl = document.getElementById('mono-canvas-coords');
        if (hudEl) {
          hudEl.innerHTML = 'LAYER: <span style="color:' + layer.hex + '; font-weight:800;">' + layer.name + ' [' + layer.wl + ']</span> | SUB-MATRIX: <span style="color:#00e5ff;">121-CELL LATTICE</span>';
        }
      }

      function addUserStroke(x, y) {
        var layerIdx = Math.floor((x / Math.max(1, logicalW)) * 12);
        if (layerIdx < 0) layerIdx = 0;
        if (layerIdx > 11) layerIdx = 11;
        userStrokes.push({
          x: x, y: y,
          vx: (Math.random() - 0.5) * 1.4, vy: (Math.random() - 0.5) * 1.4,
          layerIdx: layerIdx, life: 1.0,
          decay: 0.006 + (1 - trailHueStrength) * 0.018
        });
        if (userStrokes.length > 260) userStrokes.shift();
      }

      function addPlacedObject(x, y, type) {
        var layerIdx = Math.floor((x / Math.max(1, logicalW)) * 12);
        if (layerIdx < 0) layerIdx = 0;
        if (layerIdx > 11) layerIdx = 11;
        var icon = '★';
        if (type === 'tent') icon = '⛺';
        if (type === 'homestead') icon = '🏡';
        if (type === 'commons') icon = '★';
        if (type === 'suburb') icon = '🏘️';
        if (type === 'tower') icon = '🏢';
        if (type === 'bunker') icon = '🛡️';
        placedObjects.push({ x: x, y: y, type: type, icon: icon, layerIdx: layerIdx, pulse: 0 });
        shockwaves.push({ x: x, y: y, r: 8, maxR: 75, hex: spectrumLayers[layerIdx].hex, alpha: 0.9 });
      }

      window.syncMonopolyTokenPosition = function(tileNum) {
        playerToken.currentTile = tileNum;
        var layerWidth = logicalW / 12;
        playerToken.targetX = (tileNum - 1 + 0.5) * layerWidth;
        playerToken.targetY = logicalH * 0.5 + Math.sin(tileNum) * (logicalH * 0.22);
        var lyr = spectrumLayers[Math.max(0, Math.min(11, tileNum - 1))];
        shockwaves.push({ x: playerToken.targetX, y: playerToken.targetY, r: 10, maxR: 90, hex: lyr.hex, alpha: 0.95 });
      };

      function render2DPlane(ox, oy, w, h) {
        var bandW = w / 12;
        for (var i = 0; i < 12; i++) {
          var lyr = spectrumLayers[i];
          var bx = ox + i * bandW;
          ctx.fillStyle = 'rgba(' + lyr.rgb[0] + ',' + lyr.rgb[1] + ',' + lyr.rgb[2] + ',0.045)';
          ctx.fillRect(bx, oy, bandW, h);
          ctx.strokeStyle = 'rgba(' + lyr.rgb[0] + ',' + lyr.rgb[1] + ',' + lyr.rgb[2] + ',0.16)';
          ctx.lineWidth = (i === 5) ? 2 : 1;
          ctx.beginPath();
          ctx.moveTo(bx, oy);
          ctx.lineTo(bx, oy + h);
          ctx.stroke();
          ctx.fillStyle = 'rgba(' + lyr.rgb[0] + ',' + lyr.rgb[1] + ',' + lyr.rgb[2] + ',0.55)';
          ctx.font = 'bold 9px monospace';
          ctx.fillText(lyr.wl, bx + 4, oy + 16);
        }
        // Subtle 121-cell grid
        ctx.strokeStyle = 'rgba(0,255,102,0.04)';
        ctx.lineWidth = 1;
        for (var r = 1; r < 11; r++) {
          var ry = oy + (r / 11) * h;
          ctx.beginPath(); ctx.moveTo(ox, ry); ctx.lineTo(ox + w, ry); ctx.stroke();
        }
      }

      function render3DSphere(cx, cy, rad) {
        // Equatorial 532nm Halo
        ctx.strokeStyle = 'rgba(0,255,102,0.45)';
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.ellipse(cx, cy, rad * 1.12, rad * 0.32 * Math.cos(sphereTilt), 0, 0, Math.PI * 2);
        ctx.stroke();

        var cosR = Math.cos(sphereRotation);
        var sinR = Math.sin(sphereRotation);
        var cosT = Math.cos(sphereTilt);
        var sinT = Math.sin(sphereTilt);

        for (var i = 0; i < spherePoints.length; i++) {
          var p = spherePoints[i];
          var rx = p.x * cosR - p.z * sinR;
          var rz = p.x * sinR + p.z * cosR;
          var ry = p.y * cosT - rz * sinT;
          var rz2 = p.y * sinT + rz * cosT;

          var scale = (rz2 + 2.2) / 3.2;
          var sx = cx + rx * rad * scale;
          var sy = cy + ry * rad * scale;
          var lyr = spectrumLayers[p.layerIdx];

          ctx.fillStyle = 'rgba(' + lyr.rgb[0] + ',' + lyr.rgb[1] + ',' + lyr.rgb[2] + ',' + (0.25 + scale * 0.72) + ')';
          ctx.beginPath();
          ctx.arc(sx, sy, (p.layerIdx === 5 ? 4.2 : 2.6) * scale, 0, Math.PI * 2);
          ctx.fill();
        }
      }

      function renderLoop() {
        requestAnimationFrame(renderLoop);
        var w = logicalW;
        var h = logicalH;

        ctx.fillStyle = 'rgba(2, 6, 11, ' + (0.16 + (1 - trailHueStrength) * 0.35) + ')';
        ctx.fillRect(0, 0, w, h);

        sphereRotation += orbitSpeed;

        if (currentMode === '2d') {
          render2DPlane(0, 0, w, h);
        } else if (currentMode === '3d') {
          render3DSphere(w * 0.5, h * 0.5, Math.min(w, h) * 0.42);
        } else {
          var halfW = w * 0.5;
          render2DPlane(0, 0, halfW, h);
          ctx.strokeStyle = 'rgba(0,255,102,0.3)';
          ctx.beginPath(); ctx.moveTo(halfW, 0); ctx.lineTo(halfW, h); ctx.stroke();
          render3DSphere(halfW + halfW * 0.5, h * 0.5, Math.min(halfW, h) * 0.40);
        }

        // Render shockwaves
        for (var sw = shockwaves.length - 1; sw >= 0; sw--) {
          var wv = shockwaves[sw];
          wv.r += 2.6;
          wv.alpha *= 0.93;
          ctx.strokeStyle = wv.hex;
          ctx.globalAlpha = Math.max(0, wv.alpha);
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.arc(wv.x, wv.y, wv.r, 0, Math.PI * 2);
          ctx.stroke();
          ctx.globalAlpha = 1;
          if (wv.r >= wv.maxR || wv.alpha < 0.04) shockwaves.splice(sw, 1);
        }

        // Render user motion strokes
        for (var s = userStrokes.length - 1; s >= 0; s--) {
          var st = userStrokes[s];
          st.x += st.vx; st.y += st.vy; st.life -= st.decay;
          if (st.life <= 0) { userStrokes.splice(s, 1); continue; }
          var lyr = spectrumLayers[st.layerIdx];
          ctx.fillStyle = 'rgba(' + lyr.rgb[0] + ',' + lyr.rgb[1] + ',' + lyr.rgb[2] + ',' + st.life + ')';
          ctx.shadowColor = lyr.hex;
          ctx.shadowBlur = 10;
          ctx.beginPath();
          ctx.arc(st.x, st.y, 4.5 * st.life, 0, Math.PI * 2);
          ctx.fill();
        }
        ctx.shadowBlur = 0;

        // Render stamped architectural objects
        for (var o = 0; o < placedObjects.length; o++) {
          var obj = placedObjects[o];
          obj.pulse += 0.06;
          var olyr = spectrumLayers[obj.layerIdx];
          ctx.strokeStyle = olyr.hex;
          ctx.lineWidth = 1.5;
          ctx.beginPath();
          ctx.arc(obj.x, obj.y, 16 + Math.sin(obj.pulse) * 4, 0, Math.PI * 2);
          ctx.stroke();
          ctx.font = '18px sans-serif';
          ctx.textAlign = 'center';
          ctx.textBaseline = 'middle';
          ctx.fillText(obj.icon, obj.x, obj.y);
        }

        // Smooth Player Token Movement with Spectrum Trail
        playerToken.x += (playerToken.targetX - playerToken.x) * 0.1;
        playerToken.y += (playerToken.targetY - playerToken.y) * 0.1;
        playerToken.trail.push({ x: playerToken.x, y: playerToken.y });
        if (playerToken.trail.length > 26) playerToken.trail.shift();

        var tokLyr = spectrumLayers[Math.max(0, Math.min(11, playerToken.currentTile - 1))];
        for (var t = 0; t < playerToken.trail.length; t++) {
          var tp = playerToken.trail[t];
          var ta = (t / playerToken.trail.length) * 0.65;
          ctx.fillStyle = 'rgba(' + tokLyr.rgb[0] + ',' + tokLyr.rgb[1] + ',' + tokLyr.rgb[2] + ',' + ta + ')';
          ctx.beginPath();
          ctx.arc(tp.x, tp.y, 3 + (t / playerToken.trail.length) * 5, 0, Math.PI * 2);
          ctx.fill();
        }

        ctx.fillStyle = '#ffffff';
        ctx.shadowColor = tokLyr.hex;
        ctx.shadowBlur = 16;
        ctx.beginPath();
        ctx.arc(playerToken.x, playerToken.y, 7, 0, Math.PI * 2);
        ctx.fill();
        ctx.shadowBlur = 0;
      }

      renderLoop();
      window.syncMonopolyTokenPosition(3);
    })();


    // =========================================================================
    // DUAL-SCREEN DIGITAL HUMAN LIFE SIMULATOR & THE ENTIRE SOUL CALCULATOR
    // UPGRADED: Clickable 7 Chakras, Breathing Silhouette, Live ECG Monitor,
    // 16 Life Chapters (4 per persona), Relationship Trust Bars, 4-Axis Radar, Fixed Rx Sync
    // =========================================================================
    (function initDigitalHumanSimulator() {
      var canvas = document.getElementById('digital-human-canvas');
      if (!canvas) return;
      var ctx = canvas.getContext('2d');
      if (!ctx) return;

      var currentPersona = 'single_woman';
      var currentCycleIdx = 0;
      var animTime = 0;
      var auraHue = 140;
      var auraIntensity = 1.05;
      var stressLevel = 14;
      var heartCoherence = 94.8;
      var activeChakraIdx = 3; // Heart Center
      var chakraRipples = [];

      var relScores = { family: 84, partner: 78, friends: 86, career: 80 };

      var personaDilemmas = {
        single_woman: [
          {
            category: 'CHAPTER 01 // CAREER VELOCITY VS. INTIMACY',
            title: 'Executive VP Promotion vs. Creative Sovereignty & Dating',
            narrative: 'A global tech titan offers an executive VP role (+80% pay), but demands 65-hour weeks and constant travel—straining a budding romantic relationship, your painting studio, and aging parents.',
            oracleAdvice: '"Immediate cash surges, but somatic stress spikes +68%. Negotiating hybrid terms preserves both wealth trajectory and 532nm heart coherence."',
            choices: {
              a: { text: 'Negotiate Hybrid Advisory: Protect family dinner, studio & budding romance.', dMind: 6, dBody: 5, dSoul: 8, dCap: 7, rel: { family: 5, partner: 7, friends: 2, career: 4 }, log: 'Secured hybrid advisory terms! Autonomous income + thriving personal life.' },
              b: { text: 'Accept Full 65hr VP Role: Maximize corporate cash, pause personal life 18mo.', dMind: -7, dBody: -12, dSoul: -6, dCap: 4, rel: { family: -6, partner: -10, friends: -5, career: 12 }, log: 'Accepted 65hr VP role. Compensation soared, though exhaustion strained intimacy.' },
              c: { text: 'Launch Independent Studio: Partner with close friends on sovereign venture.', dMind: 7, dBody: 3, dSoul: 9, dCap: 6, rel: { family: 2, partner: 4, friends: 9, career: 6 }, log: 'Launched sovereign studio with trusted collaborators. Deep creative joy.' }
            }
          },
          {
            category: 'CHAPTER 02 // BOUNDARIES WITH CASUAL NETWORKS',
            title: 'High-Net-Worth Casual Suitor vs. Uncompromised Self-Worth',
            narrative: 'A charismatic investor from your network offers lavish trips and lifestyle perks, but expects emotional exclusivity without genuine reciprocity or spiritual alignment.',
            oracleAdvice: '"Transactional dynamics slowly drain vagal tone and self-respect. Clean boundaries magnetize authentic, equal partnership."',
            choices: {
              a: { text: 'Set Clear Loving Boundary: Decline transactional dynamic, honor sacred self-worth.', dMind: 5, dBody: 4, dSoul: 10, dCap: 5, rel: { family: 2, partner: 8, friends: 4, career: 2 }, log: 'Honored your boundaries with grace. Inner peace and magnetic clarity surged.' },
              b: { text: 'Enter Conditional Arrangement: Enjoy luxury travel while guarding your heart.', dMind: -5, dBody: -4, dSoul: -9, dCap: -3, rel: { family: -2, partner: -8, friends: -3, career: 4 }, log: 'Accepted conditional dinners. Emotional dissonance clouded your clarity.' },
              c: { text: 'Invest in Deep Sisterhood: Host an intentional dinner with lifelong friends.', dMind: 6, dBody: 6, dSoul: 8, dCap: 7, rel: { family: 3, partner: 2, friends: 10, career: 3 }, log: 'Deepened authentic friendship roots. Laughter restored your nervous system.' }
            }
          },
          {
            category: 'CHAPTER 03 // SOLO HOMEOWNERSHIP & SECURITY',
            title: 'Buy Your First Condo Solo vs. Rent & Invest Index Portfolio',
            narrative: 'You saved $42,000. A sunlit neighborhood condo is available near your parents, or you can keep renting affordably and compound liquidity across Treasury & index funds.',
            oracleAdvice: '"Avoid being house-poor. If housing exceeds 28% of net flow, flexible liquidity gives a solo earner vastly lower cortisol."',
            choices: {
              a: { text: 'Buy Modest Sunlit Condo w/ Roommate Suite: Build equity while keeping low burn.', dMind: 5, dBody: 4, dSoul: 7, dCap: 9, rel: { family: 6, partner: 3, friends: 4, career: 3 }, log: 'Secured sunlit condo with smart cashflow cushion near family!' },
              b: { text: 'Stretch Budget for Luxury High-Rise: Prestigious address, tight cashflow.', dMind: -4, dBody: -5, dSoul: -3, dCap: -6, rel: { family: 0, partner: 2, friends: 2, career: 5 }, log: 'Moved into luxury high-rise. Stunning views, but monthly overhead spiked stress.' },
              c: { text: 'Rent Smart & Compound 4.85% HYSA + ETFs: Maintain total geographic freedom.', dMind: 6, dBody: 5, dSoul: 6, dCap: 8, rel: { family: 1, partner: 3, friends: 4, career: 5 }, log: 'Kept living lean and compounding reserves. Calm, debt-free freedom.' }
            }
          },
          {
            category: 'CHAPTER 04 // HEALTH & SABBATICAL RENEWAL',
            title: 'Preventive Burnout Reset vs. Pushing Through Fatigue',
            narrative: 'After a year of high output, your body whispers for a 2-week restorative retreat with 532nm nature walks, sleep reset, and creative reflection.',
            oracleAdvice: '"Scheduled rest prevents involuntary breakdown. Mitochondrial repair increases next-quarter creative output by 40%."',
            choices: {
              a: { text: 'Take 14-Day Nature & Art Renewal: Disconnect inbox, restore circadian rhythm.', dMind: 8, dBody: 12, dSoul: 10, dCap: 4, rel: { family: 4, partner: 5, friends: 5, career: 2 }, log: 'Returned from nature sabbatical radiant, rested, and brimming with vision!' },
              b: { text: 'Cancel Rest & Grind Q4 Bonus: Push through fatigue on espresso.', dMind: -8, dBody: -11, dSoul: -6, dCap: 3, rel: { family: -4, partner: -4, friends: -4, career: 6 }, log: 'Collected bonus, but chronic insomnia required weeks of recovery.' },
              c: { text: 'Create Weekly 532nm Sunday Sanctuary Ritual: Build permanent sustainable rhythm.', dMind: 7, dBody: 8, dSoul: 9, dCap: 6, rel: { family: 5, partner: 5, friends: 6, career: 4 }, log: 'Built a permanent weekly sanctuary rhythm. Sustained effortless excellence.' }
            }
          }
        ],
        working_mother: [
          {
            category: 'CHAPTER 01 // MATERNAL PRESENCE VS. BOARDROOM',
            title: 'Child High Fever on Executive Pitch Morning',
            narrative: 'Your 4-year-old wakes with a 103°F fever on the morning of a major board pitch. Backup childcare fell through.',
            oracleAdvice: '"A child&rsquo;s physiological safety is sacred. Calm, honest executive delegation builds lasting trust at home and work."',
            choices: {
              a: { text: 'Stay at Bedside & Brief Trusted Deputy: Communicate with calm transparency.', dMind: 4, dBody: 3, dSoul: 12, dCap: 8, rel: { family: 12, partner: 6, friends: 2, career: 3 }, log: 'Stayed beside your child. Deputy crushed the deck; leadership admired your integrity.' },
              b: { text: 'Rush to Pitch & Leave Child with Acquaintance: Power through inner panic.', dMind: -10, dBody: -8, dSoul: -12, dCap: -4, rel: { family: -10, partner: -4, friends: -2, career: 6 }, log: 'Delivered pitch through severe anxiety. Child cried; heavy guilt lingered.' },
              c: { text: 'Present Remotely from Quiet Room: Soothe child while leading sharp video call.', dMind: 3, dBody: -1, dSoul: 7, dCap: 6, rel: { family: 7, partner: 4, friends: 2, career: 5 }, log: 'Led crisp video pitch while holding child. Authentic human leadership won the room.' }
            }
          },
          {
            category: 'CHAPTER 02 // CHILDCARE RUNWAY VS. SLEEP',
            title: '35% Daycare Tuition Hike vs. Midnight Freelancing',
            narrative: 'Daycare tuition rises 35%. Tempted to work 9 PM–1 AM side contracts, sacrificing sleep and partner connection.',
            oracleAdvice: '"Sleep deprivation erodes immunity. Neighborhood cooperative pods save $1,200+/mo while building genuine village support."',
            choices: {
              a: { text: 'Launch 3-Family Childcare Co-Op Pod: Rotate afternoons with trusted local moms.', dMind: 6, dBody: 7, dSoul: 9, dCap: 9, rel: { family: 8, partner: 6, friends: 10, career: 3 }, log: 'Built thriving neighborhood childcare pod! Saved $1,400/mo and gained sisterhood.' },
              b: { text: 'Grind Midnight Freelance Shifts: Trade sleep for full private tuition.', dMind: -9, dBody: -14, dSoul: -7, dCap: -3, rel: { family: -4, partner: -8, friends: -5, career: 5 }, log: 'Kept tuition paid, but severe sleep deficit triggered burnout.' },
              c: { text: 'Negotiate Employer Childcare Stipend + Simplify Budget: Protect evening rest.', dMind: 5, dBody: 6, dSoul: 8, dCap: 8, rel: { family: 6, partner: 5, friends: 3, career: 5 }, log: 'Won $500/mo employer benefit and protected calm family bedtime stories.' }
            }
          },
          {
            category: 'CHAPTER 03 // FAMILY NUTRITION & GROCERY BUDGET',
            title: 'Exhausted Drive-Thru Habit vs. Sunday Prep & Weekly Deals',
            narrative: 'Busy weeknights led to $600/mo in fast food, leaving everyone sluggish. You want clean 532nm family meals without breaking the bank.',
            oracleAdvice: '"Batch-cooking weekly circular staples (salmon, greens, brown rice) cuts food spend 45% and lifts children&rsquo;s focus."',
            choices: {
              a: { text: 'Shop Weekly Store Deals & Cook Together Sunday: Turn meal prep into family joy.', dMind: 6, dBody: 11, dSoul: 8, dCap: 8, rel: { family: 9, partner: 6, friends: 3, career: 2 }, log: 'Clipped weekly circular deals! Kids loved cooking; energy soared and saved $260/mo.' },
              b: { text: 'Keep Convenience Delivery Apps: Save prep time, absorb cost & fatigue.', dMind: -3, dBody: -8, dSoul: -3, dCap: -6, rel: { family: -2, partner: -2, friends: 0, career: 2 }, log: 'Saved 2 hours weekly, though processed meals and $28 delivery fees added up.' },
              c: { text: 'Start Potluck Meal-Swap with 2 Neighbor Families: Cook once, eat fresh 3 nights!', dMind: 5, dBody: 9, dSoul: 10, dCap: 7, rel: { family: 7, partner: 5, friends: 9, career: 2 }, log: 'Started neighbor meal-swap! Fresh home cooking every weeknight with half the work.' }
            }
          },
          {
            category: 'CHAPTER 04 // MATERNAL IDENTITY & SELF-CARE',
            title: 'Reclaiming Your Own Dreams Beyond Caretaking',
            narrative: 'Everyone depends on you—kids, partner, boss, parents. You realize you haven&rsquo;t painted, exercised, or spent an unhurried hour alone in 5 months.',
            oracleAdvice: '"A nourished mother radiates stability to the entire household. Protecting 3 hours/week for your soul is essential maintenance, never selfishness."',
            choices: {
              a: { text: 'Claim Protected 3-Hour Weekly Creative & Wellness Window: Share schedule openly.', dMind: 8, dBody: 10, dSoul: 11, dCap: 6, rel: { family: 6, partner: 7, friends: 6, career: 4 }, log: 'Reclaimed your creative spark! Family thrived alongside your renewed joy.' },
              b: { text: 'Keep Putting Yourself Last: Postpone personal joy until kids graduate.', dMind: -7, dBody: -9, dSoul: -9, dCap: -3, rel: { family: -3, partner: -5, friends: -6, career: 0 }, log: 'Silent resentment quietly built beneath exhaustion.' },
              c: { text: 'Launch Micro-Passion Project with Family Cheering You On: Model bold living.', dMind: 7, dBody: 6, dSoul: 10, dCap: 8, rel: { family: 8, partner: 7, friends: 5, career: 7 }, log: 'Kids watched you pursue your passion with courage—priceless legacy!' }
            }
          }
        ],
        married: [
          {
            category: 'CHAPTER 01 // MORTGAGE STRESS & INTIMACY',
            title: 'Administrative Roommate Rut vs. Honest Heart Reset',
            narrative: 'Dual careers and mortgage inflation turned your marriage into a logistics spreadsheet. Warmth and deep conversation have faded.',
            oracleAdvice: '"Unspoken financial fear breeds coldness. Device-free nature dialogue dissolves armor and realigns shared destiny."',
            choices: {
              a: { text: 'Unplug for Weekend Nature Dialogue: Share fears openly without blame.', dMind: 6, dBody: 6, dSoul: 10, dCap: 9, rel: { family: 6, partner: 14, friends: 2, career: 2 }, log: 'Walked beneath green trees with zero phones. Rekindled deep tenderness and unity!' },
              b: { text: 'Work Extra Overtime to Out-Earn Stress: Avoid vulnerable talks.', dMind: -6, dBody: -8, dSoul: -8, dCap: -4, rel: { family: -3, partner: -10, friends: -3, career: 6 }, log: 'Bank balance rose slightly, but emotional distance widened.' },
              c: { text: 'Restructure Budget Together & Schedule Weekly Date Night: Make love non-negotiable.', dMind: 7, dBody: 5, dSoul: 8, dCap: 8, rel: { family: 5, partner: 11, friends: 3, career: 3 }, log: 'Cut $900/mo in clutter and locked in sacred Friday date nights.' }
            }
          },
          {
            category: 'CHAPTER 02 // IN-LAW BOUNDARIES & SOVEREIGNTY',
            title: 'Generous In-Law Down Payment Gift vs. Unspoken Control',
            narrative: 'Affluent in-laws offer $150,000 toward a larger house, but expect unannounced visits and parenting veto rights.',
            oracleAdvice: '"Money with invisible strings costs more in marital peace than its face value. Speak as one united team."',
            choices: {
              a: { text: 'United Spousal Boundary Talk: Accept only with warm, explicit autonomy agreements.', dMind: 6, dBody: 4, dSoul: 8, dCap: 8, rel: { family: 7, partner: 10, friends: 2, career: 2 }, log: 'Spoke as one united team. Respectful boundaries honored by everyone!' },
              b: { text: 'Take the Check Quietly: Endure unannounced drops-ins for the bigger house.', dMind: -7, dBody: -5, dSoul: -9, dCap: -4, rel: { family: -6, partner: -9, friends: -2, career: 0 }, log: 'House is huge, yet unspoken boundary violations sparked constant friction.' },
              c: { text: 'Decline Gracefully & Buy Independently: Choose modest home with 100% peace.', dMind: 7, dBody: 5, dSoul: 10, dCap: 9, rel: { family: 4, partner: 11, friends: 3, career: 3 }, log: 'Purchased cozy sovereign home independently. Pure freedom inside your own walls.' }
            }
          },
          {
            category: 'CHAPTER 03 // CAREER RELOCATION CROSSROADS',
            title: 'Spouse Dream Job Out-of-State vs. Your Local Roots',
            narrative: 'Your partner receives a once-in-a-decade leadership offer 800 miles away. Moving uproots your local clients and close friends.',
            oracleAdvice: '"Evaluate total family flourishing—not just one salary. Remote transition plans turn win-lose choices into win-win adventures."',
            choices: {
              a: { text: 'Co-Design 6-Month Remote Transition: Negotiate relocation stipend + remote portability.', dMind: 7, dBody: 5, dSoul: 9, dCap: 10, rel: { family: 6, partner: 11, friends: 4, career: 8 }, log: 'Crafted win-win hybrid plan! Both careers flourished in a fresh sunlit chapter.' },
              b: { text: 'Veto Move Out of Fear: Preserve comfort zone, risk spouse resentment.', dMind: -4, dBody: -2, dSoul: -6, dCap: -4, rel: { family: 2, partner: -9, friends: 3, career: 1 }, log: 'Stayed local, though unspoken regret lingered in evening conversations.' },
              c: { text: 'Sacrifice Everything Silently: Follow without negotiating your own needs.', dMind: -6, dBody: -5, dSoul: -5, dCap: -5, rel: { family: -2, partner: -3, friends: -7, career: -8 }, log: 'Moved without a plan for your purpose; isolation took months to heal.' }
            }
          },
          {
            category: 'CHAPTER 04 // GENERATIONAL LEGACY & WEALTH',
            title: 'Building a Family Trust & Teaching Kids Financial Peace',
            narrative: 'Your household savings reached a milestone! How do you deploy your surplus for the next decade?',
            oracleAdvice: '"Generational wealth is 50% balance sheet and 50% emotional wisdom passed down around the dinner table."',
            choices: {
              a: { text: 'Fund Family Emergency Vault + Kids Education + Monthly Community Giving.', dMind: 7, dBody: 6, dSoul: 12, dCap: 12, rel: { family: 10, partner: 10, friends: 6, career: 5 }, log: 'Established multi-generational family peace and charitable legacy!' },
              b: { text: 'Upgrade Both Cars to Luxury Leases: Display outward success.', dMind: -4, dBody: -2, dSoul: -5, dCap: -8, rel: { family: -2, partner: 1, friends: 1, career: 2 }, log: 'Flashy driveway, though $1,400/mo in lease payments shrank freedom runway.' },
              c: { text: 'Invest in Green Cooperative Real Estate Together: Build passive freedom.', dMind: 8, dBody: 5, dSoul: 9, dCap: 11, rel: { family: 7, partner: 9, friends: 5, career: 6 }, log: 'Acquired eco-cooperative asset together—passive income covers family bills!' }
            }
          }
        ],
        networks: [
          {
            category: 'CHAPTER 01 // LOYALTY VS. HYPE',
            title: 'Childhood Friend Medical Hardship vs. Flashy Syndicate Pitch',
            narrative: 'A loyal childhood friend faces unexpected medical bills. Same day, a flashy acquaintance pitches a hyped crypto syndicate promising 5x returns.',
            oracleAdvice: '"Speculative hype evaporates; standing beside a true friend in the valley creates unbreakable lifetime trust."',
            choices: {
              a: { text: 'Direct Loving Gift to Friend: Support without strings or awkward debt.', dMind: 5, dBody: 4, dSoul: 12, dCap: 9, rel: { family: 4, partner: 4, friends: 14, career: 2 }, log: 'Lifted a loyal friend out of crisis. Heart coherence and brotherhood peaked!' },
              b: { text: 'Chase Flashy 5x Syndicate: Bet reserves on acquaintance hype.', dMind: -8, dBody: -6, dSoul: -10, dCap: -9, rel: { family: -2, partner: -4, friends: -10, career: -3 }, log: 'Syndicate froze in volatility; lost both capital and precious friendship trust.' },
              c: { text: 'Organize Community Mutual Aid Pool: Contribute personally & rally 8 friends.', dMind: 7, dBody: 4, dSoul: 10, dCap: 8, rel: { family: 4, partner: 4, friends: 12, career: 5 }, log: 'Rallied entire friend circle! Covered medical bill 100% while protecting everyone.' }
            }
          },
          {
            category: 'CHAPTER 02 // DIGITAL NOISE VS. REAL PRESENCE',
            title: '300 Shallow Social Contacts vs. 5 Deep Soul Allies',
            narrative: 'Your phone buzzes nonstop with superficial networking chats and comparison feeds, leaving you drained yet strangely lonely.',
            oracleAdvice: '"Human neurobiology thrives on 5–12 high-trust relationships, not 5,000 algorithmic impressions."',
            choices: {
              a: { text: 'Mute Noise & Host Monthly Unplugged Salon for 6 Deep Allies.', dMind: 9, dBody: 7, dSoul: 11, dCap: 8, rel: { family: 4, partner: 5, friends: 12, career: 6 }, log: 'Launched monthly candlelit salon. Life-changing ideas and genuine joy flowed!' },
              b: { text: 'Double Down on Clout Networking Parties: Chase status optics.', dMind: -6, dBody: -6, dSoul: -8, dCap: -3, rel: { family: -3, partner: -3, friends: -6, career: 4 }, log: 'Collected 40 business cards and zero genuine phone calls when it mattered.' },
              c: { text: 'Curate High-Integrity Builder Circle: Mentor 2 rising creatives.', dMind: 8, dBody: 5, dSoul: 9, dCap: 9, rel: { family: 3, partner: 3, friends: 8, career: 10 }, log: 'Mentorship sparked fresh purpose and organic referrals.' }
            }
          },
          {
            category: 'CHAPTER 03 // CASUAL FRIENDSHIP BOUNDARIES',
            title: 'Energy-Draining Friend Who Only Calls in Drama',
            narrative: 'An old acquaintance repeatedly vents for 2 hours every week without asking how you are or taking any action to change.',
            oracleAdvice: '"Compassion without boundaries turns into resentment. Loving honesty gives both people room to grow."',
            choices: {
              a: { text: 'Set Warm Time Boundary: Offer 20 minutes of solution-focused encouragement.', dMind: 7, dBody: 6, dSoul: 8, dCap: 6, rel: { family: 2, partner: 4, friends: 6, career: 4 }, log: 'Protected your peace with kindness! Friend actually started taking ownership.' },
              b: { text: 'Keep Absorbing 2-Hour Drama Calls: Say yes out of guilt.', dMind: -7, dBody: -6, dSoul: -6, dCap: -4, rel: { family: -2, partner: -3, friends: -3, career: -2 }, log: 'Left every evening emotionally depleted and behind on your own goals.' },
              c: { text: 'Invite Them to a Morning 532nm Walk Instead of Phone Venting.', dMind: 6, dBody: 8, dSoul: 8, dCap: 5, rel: { family: 2, partner: 3, friends: 8, career: 2 }, log: 'Sunlight and movement shifted their entire mindset from drama to hope!' }
            }
          },
          {
            category: 'CHAPTER 04 // NEIGHBORHOOD COMMONS LEGACY',
            title: 'Turning Casual Neighbors into a Resilient Local Village',
            narrative: 'Power flickers during a storm and you realize nobody on your block knows each other&rsquo;s names.',
            oracleAdvice: '"Local resilience is the ultimate insurance policy. Knowing your neighbors raises safety, joy, and collective wealth."',
            choices: {
              a: { text: 'Host Block Coffee & Tool-Library Exchange: Connect 12 households.', dMind: 7, dBody: 6, dSoul: 12, dCap: 10, rel: { family: 8, partner: 7, friends: 12, career: 5 }, log: 'Created a living neighborhood village! Shared tools, garden veggies, and real safety.' },
              b: { text: 'Install Higher Fences & Stay Isolated: Handle everything solo.', dMind: -4, dBody: -3, dSoul: -7, dCap: -4, rel: { family: -2, partner: -2, friends: -6, career: 0 }, log: 'Private and quiet, yet isolated when real-world storms hit.' },
              c: { text: 'Create Local Emergency & Grocery Bulk-Buy Group Chat.', dMind: 6, dBody: 5, dSoul: 9, dCap: 9, rel: { family: 6, partner: 5, friends: 9, career: 4 }, log: 'Neighborhood bulk-buy cut everyone&rsquo;s produce bill 25%!' }
            }
          }
        ]
      };

      var chakraNodes = [
        { name: 'Root (Muladhara)', wl: '660nm', yRel: 0.90, col: '#ff1744', hue: 350, radius: 5.5, msg: 'Grounded survival & financial foundation stabilized.' },
        { name: 'Sacral (Svadhisthana)', wl: '600nm', yRel: 0.78, col: '#ff9100', hue: 30, radius: 5.5, msg: 'Creative flow & healthy emotional boundaries energized.' },
        { name: 'Solar Plexus (Manipura)', wl: '580nm', yRel: 0.65, col: '#ffc400', hue: 48, radius: 5.5, msg: 'Personal willpower & sovereign confidence ignited.' },
        { name: 'Heart (Anahata) ★', wl: '532nm', yRel: 0.50, col: '#00ff66', hue: 140, radius: 8.5, isHeart: true, msg: '532nm Emerald Heart Equilibrium locked—vagal calm restored!' },
        { name: 'Throat (Vishuddha)', wl: '495nm', yRel: 0.36, col: '#00e5ff', hue: 190, radius: 5.5, msg: 'Honest, compassionate communication aligned.' },
        { name: 'Third Eye (Ajna)', wl: '440nm', yRel: 0.23, col: '#2979ff', hue: 220, radius: 5.5, msg: 'Intuitive clarity & optical pattern vision sharpened.' },
        { name: 'Crown (Sahasrara)', wl: '410nm', yRel: 0.10, col: '#d500f9', hue: 285, radius: 6.5, msg: 'Universal harmonic perspective & spiritual peace awakened.' }
      ];

      var particles = [];
      for (var p = 0; p < 48; p++) {
        particles.push({
          x: (Math.random() - 0.5) * 180, y: Math.random() * 230,
          vx: (Math.random() - 0.5) * 0.35, vy: -0.3 - Math.random() * 0.55,
          life: Math.random() * 100, maxLife: 95 + Math.random() * 65,
          size: 1.2 + Math.random() * 2.2
        });
      }

      // Clickable 7 Chakras on Digital Human Canvas!
      canvas.addEventListener('click', function(e) {
        var rect = canvas.getBoundingClientRect();
        var sx = (e.clientX - rect.left) * (canvas.width / Math.max(1, rect.width));
        var sy = (e.clientY - rect.top) * (canvas.height / Math.max(1, rect.height));
        var centerX = canvas.width * 0.5;
        var headY = 44;
        var hipY = 178;

        var closestIdx = -1;
        var minDist = 28;
        for (var i = 0; i < chakraNodes.length; i++) {
          var cy = headY + (hipY - headY) * chakraNodes[i].yRel;
          var d = Math.sqrt(Math.pow(sx - centerX, 2) + Math.pow(sy - cy, 2));
          if (d < minDist) {
            minDist = d;
            closestIdx = i;
          }
        }
        if (closestIdx >= 0) {
          activeChakraIdx = closestIdx;
          var ch = chakraNodes[closestIdx];
          auraHue = ch.hue;
          auraIntensity = 1.3;
          stressLevel = Math.max(8, stressLevel - 3);
          var cyHit = headY + (hipY - headY) * ch.yRel;
          chakraRipples.push({ x: centerX, y: cyHit, r: 8, maxR: 95, col: ch.col, alpha: 0.95 });

          var chEl = document.getElementById('human-chakra-active');
          if (chEl) { chEl.textContent = ch.wl + ' ' + ch.name.toUpperCase(); chEl.style.color = ch.col; }
          var stEl = document.getElementById('human-stress-val');
          if (stEl) { stEl.textContent = stressLevel + '% (' + (stressLevel > 40 ? 'ELEVATED' : 'LOW') + ')'; stEl.style.color = stressLevel > 40 ? '#ff5555' : '#00ff66'; }
          var stream = document.getElementById('choice-consequence-stream');
          if (stream) stream.innerHTML = '<span style="color:' + ch.col + ';">✦ CHAKRA HARMONIZED [' + ch.wl + ']:</span> ' + ch.msg;
          if (window.adjustSoulCalculator) window.adjustSoulCalculator(1, 2, 2, 1);
        }
      });

      function renderDigitalHuman() {
        requestAnimationFrame(renderDigitalHuman);
        animTime += 0.04;

        var w = canvas.width;
        var h = canvas.height;
        ctx.clearRect(0, 0, w, h);

        var centerX = w * 0.5;
        var breath = Math.sin(animTime * 0.85) * 3.5; // Smooth respiratory expansion
        var headY = 44;
        var shoulderY = 74;
        var hipY = 178;

        // Subtle holographic grid
        ctx.strokeStyle = 'rgba(0, 255, 102, 0.045)';
        ctx.lineWidth = 1;
        for (var gx = 20; gx < w; gx += 32) {
          ctx.beginPath(); ctx.moveTo(gx, 0); ctx.lineTo(gx, h - 38); ctx.stroke();
        }

        // Dynamic Radiating Aura
        var auraY = 112;
        var auraRad = (118 + breath * 2.5) * auraIntensity;
        var auraGrad = ctx.createRadialGradient(centerX, auraY, 10, centerX, auraY, auraRad);
        auraGrad.addColorStop(0, 'hsla(' + auraHue + ', 100%, 55%, 0.28)');
        auraGrad.addColorStop(0.55, 'hsla(' + auraHue + ', 85%, 45%, 0.11)');
        auraGrad.addColorStop(1, 'hsla(' + auraHue + ', 70%, 30%, 0)');
        ctx.fillStyle = auraGrad;
        ctx.beginPath();
        ctx.arc(centerX, auraY, auraRad, 0, Math.PI * 2);
        ctx.fill();

        // Upward Rising Biophoton Particles
        for (var pi = 0; pi < particles.length; pi++) {
          var pt = particles[pi];
          pt.x += pt.vx; pt.y += pt.vy; pt.life++;
          if (pt.life > pt.maxLife || pt.y < 8) {
            pt.x = (Math.random() - 0.5) * 90;
            pt.y = 215; pt.life = 0;
          }
          var pAlpha = (1 - pt.life / pt.maxLife) * 0.55;
          ctx.fillStyle = 'hsla(' + auraHue + ', 90%, 65%, ' + pAlpha + ')';
          ctx.beginPath();
          ctx.arc(centerX + pt.x, pt.y, pt.size, 0, Math.PI * 2);
          ctx.fill();
        }

        // Anatomical Breathing Holographic Silhouette
        ctx.save();
        ctx.strokeStyle = 'hsla(' + auraHue + ', 95%, 65%, 0.78)';
        ctx.fillStyle = 'hsla(' + auraHue + ', 90%, 50%, 0.08)';
        ctx.lineWidth = 1.6;
        ctx.shadowColor = 'hsl(' + auraHue + ', 100%, 55%)';
        ctx.shadowBlur = 10;

        // Head
        ctx.beginPath();
        ctx.ellipse(centerX, headY, 15, 19, 0, 0, Math.PI * 2);
        ctx.fill(); ctx.stroke();

        // Torso contour (breathes smoothly!)
        ctx.beginPath();
        ctx.moveTo(centerX - 8, headY + 19);
        ctx.lineTo(centerX - (34 + breath * 0.7), shoulderY);
        ctx.quadraticCurveTo(centerX - (30 + breath * 0.5), 124, centerX - 20, hipY);
        ctx.lineTo(centerX + 20, hipY);
        ctx.quadraticCurveTo(centerX + (30 + breath * 0.5), 124, centerX + (34 + breath * 0.7), shoulderY);
        ctx.lineTo(centerX + 8, headY + 19);
        ctx.closePath();
        ctx.fill(); ctx.stroke();

        // Arms & Energy Palms
        ctx.beginPath();
        ctx.moveTo(centerX - (34 + breath * 0.7), shoulderY);
        ctx.quadraticCurveTo(centerX - 52, 118, centerX - 42, 165);
        ctx.moveTo(centerX + (34 + breath * 0.7), shoulderY);
        ctx.quadraticCurveTo(centerX + 52, 118, centerX + 42, 165);
        ctx.stroke();

        // Legs
        ctx.beginPath();
        ctx.moveTo(centerX - 15, hipY); ctx.lineTo(centerX - 22, 224);
        ctx.moveTo(centerX + 15, hipY); ctx.lineTo(centerX + 22, 224);
        ctx.stroke();

        // Central Luminous Spinal Meridian
        ctx.strokeStyle = 'rgba(255,255,255,0.45)';
        ctx.lineWidth = 1.2;
        ctx.beginPath();
        ctx.moveTo(centerX, headY + 14);
        ctx.lineTo(centerX, hipY);
        ctx.stroke();
        ctx.restore();

        // Chakra Ripples
        for (var ri = chakraRipples.length - 1; ri >= 0; ri--) {
          var rp = chakraRipples[ri];
          rp.r += 2.4; rp.alpha *= 0.92;
          ctx.strokeStyle = rp.col;
          ctx.globalAlpha = Math.max(0, rp.alpha);
          ctx.lineWidth = 2;
          ctx.beginPath(); ctx.arc(rp.x, rp.y, rp.r, 0, Math.PI * 2); ctx.stroke();
          ctx.globalAlpha = 1;
          if (rp.r >= rp.maxR || rp.alpha < 0.04) chakraRipples.splice(ri, 1);
        }

        // Draw 7 Interactive Chakras along Spine
        for (var ci = 0; ci < chakraNodes.length; ci++) {
          var ch = chakraNodes[ci];
          var cy = headY + (hipY - headY) * ch.yRel;
          var pulse = (ci === activeChakraIdx || ch.isHeart) ? (1.0 + 0.28 * Math.sin(animTime * 3.2)) : 1.0;
          var cr = ch.radius * pulse;

          if (ci === activeChakraIdx) {
            ctx.strokeStyle = ch.col;
            ctx.lineWidth = 1.5;
            ctx.beginPath();
            ctx.arc(centerX, cy, cr + 7, 0, Math.PI * 2);
            ctx.stroke();
          }

          ctx.fillStyle = ch.col;
          ctx.shadowColor = ch.col;
          ctx.shadowBlur = 10;
          ctx.beginPath();
          ctx.arc(centerX, cy, cr, 0, Math.PI * 2);
          ctx.fill();
          ctx.shadowBlur = 0;

          ctx.strokeStyle = '#ffffff';
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.arc(centerX, cy, cr + 1.5, 0, Math.PI * 2);
          ctx.stroke();
        }

        // Live Scrolling ECG Rhythm Strip at Bottom of Biometric Canvas
        var ecgY = h - 22;
        ctx.fillStyle = 'rgba(1, 10, 18, 0.85)';
        ctx.fillRect(0, h - 38, w, 38);
        ctx.strokeStyle = 'rgba(0, 255, 102, 0.2)';
        ctx.beginPath(); ctx.moveTo(0, h - 38); ctx.lineTo(w, h - 38); ctx.stroke();

        var bpmFreq = 0.085 + (stressLevel / 100.0) * 0.07;
        ctx.strokeStyle = stressLevel > 45 ? '#ffaa00' : '#00ff66';
        ctx.lineWidth = 1.6;
        ctx.beginPath();
        for (var ex = 0; ex < w; ex += 3) {
          var phase = ((ex * bpmFreq) - animTime * 2.2) % (Math.PI * 2);
          if (phase < 0) phase += Math.PI * 2;
          var amp = Math.sin(phase * 2.0) * 2.0;
          if (phase > 2.6) {
            if (phase < 3.4) {
              amp = Math.sin((phase - 2.6) * 7.8) * 13;
            }
          }
          if (ex === 0) ctx.moveTo(ex, ecgY - amp);
          else ctx.lineTo(ex, ecgY - amp);
        }
        ctx.stroke();
      }
      renderDigitalHuman();

      function updateRelationshipBars() {
        var keys = ['family', 'partner', 'friends', 'career'];
        for (var i = 0; i < keys.length; i++) {
          var k = keys[i];
          var v = Math.max(10, Math.min(100, relScores[k]));
          relScores[k] = v;
          var valEl = document.getElementById('rel-' + k + '-val');
          var barEl = document.getElementById('rel-' + k + '-bar');
          if (valEl) valEl.textContent = v + '%';
          if (barEl) barEl.style.width = v + '%';
        }
      }

      function syncDilemmaCardUI() {
        var dilemmas = personaDilemmas[currentPersona];
        if (!dilemmas) return;
        var d = dilemmas[currentCycleIdx % dilemmas.length];
        if (!d) return;

        var catEl = document.getElementById('dilemma-category-badge');
        var cycEl = document.getElementById('dilemma-cycle-badge');
        var titEl = document.getElementById('dilemma-title');
        var narEl = document.getElementById('dilemma-narrative');
        var advEl = document.getElementById('ai-oracle-advice');
        var chAEl = document.getElementById('choice-a-text');
        var chBEl = document.getElementById('choice-b-text');
        var chCEl = document.getElementById('choice-c-text');
        var outcomePanel = document.getElementById('dilemma-outcome-panel');
        var choicesWrap = document.getElementById('dilemma-choices-container');

        if (catEl) catEl.textContent = d.category;
        if (cycEl) cycEl.textContent = 'CHAPTER: 0' + ((currentCycleIdx % dilemmas.length) + 1) + ' / 0' + dilemmas.length;
        if (titEl) titEl.textContent = d.title;
        if (narEl) narEl.textContent = d.narrative;
        if (advEl) advEl.innerHTML = d.oracleAdvice;
        if (chAEl) chAEl.textContent = d.choices.a.text;
        if (chBEl) chBEl.textContent = d.choices.b.text;
        if (chCEl) chCEl.textContent = d.choices.c.text;
        if (outcomePanel) outcomePanel.style.display = 'none';
        if (choicesWrap) choicesWrap.style.display = 'flex';
      }

      // Persona Tab Buttons
      var personaBtns = document.querySelectorAll('.persona-btn');
      personaBtns.forEach(function(btn) {
        btn.addEventListener('click', function() {
          personaBtns.forEach(function(b) {
            b.classList.remove('active');
            b.style.background = 'rgba(5,15,25,0.7)';
            b.style.borderColor = 'rgba(0,229,255,0.3)';
            b.style.color = '#8ce4a7';
          });
          btn.classList.add('active');
          btn.style.background = 'rgba(0,255,102,0.15)';
          btn.style.borderColor = '#00ff66';
          btn.style.color = '#ffffff';

          currentPersona = btn.getAttribute('data-persona');
          currentCycleIdx = 0;
          syncDilemmaCardUI();
          var stream = document.getElementById('choice-consequence-stream');
          if (stream) stream.textContent = '⟦ PERSONA ACTIVE ⟧ Loaded 4-chapter life arc for ' + currentPersona.replace('_', ' ').toUpperCase() + '.';
        });
      });

      // Choice Buttons -> Display Outcome Card + Delta Pills + Next Chapter Button!
      var choiceBtns = document.querySelectorAll('.dilemma-choice-btn');
      choiceBtns.forEach(function(btn) {
        btn.addEventListener('click', function() {
          var choiceKey = btn.getAttribute('data-choice');
          var dilemmas = personaDilemmas[currentPersona];
          if (!dilemmas) return;
          var d = dilemmas[currentCycleIdx % dilemmas.length];
          if (!d) return;
          var outcome = d.choices[choiceKey];
          if (!outcome) return;

          if (choiceKey === 'a') {
            auraHue = 140; auraIntensity = 1.32;
            stressLevel = Math.max(8, stressLevel - 7);
            heartCoherence = Math.min(99.4, heartCoherence + 3.5);
          } else if (choiceKey === 'b') {
            auraHue = 22; auraIntensity = 0.85;
            stressLevel = Math.min(88, stressLevel + 16);
            heartCoherence = Math.max(54.0, heartCoherence - 12.0);
          } else {
            auraHue = 190; auraIntensity = 1.18;
            stressLevel = Math.max(10, stressLevel - 4);
            heartCoherence = Math.min(97.0, heartCoherence + 2.2);
          }

          if (outcome.rel) {
            relScores.family += (outcome.rel.family || 0);
            relScores.partner += (outcome.rel.partner || 0);
            relScores.friends += (outcome.rel.friends || 0);
            relScores.career += (outcome.rel.career || 0);
            updateRelationshipBars();
          }

          var auraStat = document.getElementById('human-aura-status');
          var stressVal = document.getElementById('human-stress-val');
          var bpmEl = document.getElementById('human-bpm-status');
          var bpm = Math.round(62 + stressLevel * 0.55);
          if (auraStat) {
            auraStat.innerHTML = '<span style="color:' + (heartCoherence >= 85 ? '#00ff66' : '#ffaa00') + ';">' + heartCoherence.toFixed(1) + '% [' + (heartCoherence >= 85 ? 'COHERENT' : 'STRAINED') + ']</span>';
          }
          if (stressVal) {
            stressVal.textContent = stressLevel + '% (' + (stressLevel > 40 ? 'ELEVATED' : 'LOW') + ')';
            stressVal.style.color = stressLevel > 40 ? '#ff5555' : '#00ff66';
          }
          if (bpmEl) {
            bpmEl.textContent = bpm + ' BPM [' + (bpm > 85 ? 'SYMPATHETIC' : 'COHERENT') + ']';
            bpmEl.style.color = bpm > 85 ? '#ffaa00' : '#00ff66';
          }

          // Render Outcome Delta Panel
          var outcomePanel = document.getElementById('dilemma-outcome-panel');
          var deltasEl = document.getElementById('dilemma-outcome-deltas');
          var storyEl = document.getElementById('dilemma-outcome-story');
          var choicesWrap = document.getElementById('dilemma-choices-container');

          var chips = '';
          function mkChip(val, lbl) {
            if (!val) return '';
            return '<span class="delta-chip ' + (val > 0 ? 'pos' : 'neg') + '">' + (val > 0 ? '+' : '') + val + ' ' + lbl + '</span>';
          }
          chips += mkChip(outcome.dMind, 'MIND') + mkChip(outcome.dBody, 'BODY') + mkChip(outcome.dSoul, 'SOUL') + mkChip(outcome.dCap, 'CAPITAL');

          if (deltasEl) deltasEl.innerHTML = chips;
          if (storyEl) storyEl.textContent = outcome.log;
          if (outcomePanel) outcomePanel.style.display = 'block';
          if (choicesWrap) choicesWrap.style.display = 'none';

          var stream = document.getElementById('choice-consequence-stream');
          if (stream) stream.innerHTML = '<strong>⟦ CHAPTER RESOLVED ⟧</strong> ' + outcome.log;

          if (window.adjustSoulCalculator) {
            window.adjustSoulCalculator(outcome.dMind, outcome.dBody, outcome.dSoul, outcome.dCap);
          }
        });
      });

      var nextChapterBtn = document.getElementById('btn-next-dilemma-chapter');
      if (nextChapterBtn) {
        nextChapterBtn.addEventListener('click', function() {
          currentCycleIdx++;
          syncDilemmaCardUI();
        });
      }

      updateRelationshipBars();
      syncDilemmaCardUI();
    })();


    // PART B: THE ENTIRE SOUL CALCULATOR ENGINE (WITH 4-AXIS RADAR & LIVE SUB-METRICS)
    (function initSoulCalculatorEngine() {
      var gaugeCanvas = document.getElementById('soul-gauge-canvas');
      if (!gaugeCanvas) return;
      var gCtx = gaugeCanvas.getContext('2d');
      if (!gCtx) return;
      var radarCanvas = document.getElementById('soul-radar-canvas');
      var rCtx = radarCanvas ? radarCanvas.getContext('2d') : null;

      var pillars = { mind: 86, body: 82, soul: 94, capital: 89 };
      var rxMultiplier = 1.0;
      var rxLabel = '20/20 [OPTIMAL 1.00x]';
      var currentWavelength = 532;

      function computeMasterSoulScore() {
        var geometricMean = Math.pow(pillars.mind * pillars.body * pillars.soul * pillars.capital, 0.25);
        var wlOffset = Math.abs(currentWavelength - 532);
        var wlPenalty = 1.0 - (wlOffset / 650.0);
        var finalScore = Math.round(geometricMean * wlPenalty * rxMultiplier);
        if (finalScore > 100) finalScore = 100;
        if (finalScore < 0) finalScore = 0;
        return finalScore;
      }

      function drawSoulRadar() {
        if (!rCtx) return;
        var w = radarCanvas.width;
        var h = radarCanvas.height;
        rCtx.clearRect(0, 0, w, h);
        var cx = w * 0.5;
        var cy = h * 0.5;
        var maxR = 100;

        // Concentric diamond grid rings
        for (var ring = 1; ring <= 4; ring++) {
          var rr = (ring / 4) * maxR;
          rCtx.strokeStyle = 'rgba(0, 229, 255, 0.16)';
          rCtx.lineWidth = 1.5;
          rCtx.beginPath();
          rCtx.moveTo(cx, cy - rr);
          rCtx.lineTo(cx + rr, cy);
          rCtx.lineTo(cx, cy + rr);
          rCtx.lineTo(cx - rr, cy);
          rCtx.closePath();
          rCtx.stroke();
        }

        // Cross axes
        rCtx.strokeStyle = 'rgba(0, 255, 102, 0.25)';
        rCtx.beginPath();
        rCtx.moveTo(cx, cy - maxR); rCtx.lineTo(cx, cy + maxR);
        rCtx.moveTo(cx - maxR, cy); rCtx.lineTo(cx + maxR, cy);
        rCtx.stroke();

        // Data polygon (Top=Mind, Right=Capital, Bottom=Body, Left=Soul)
        var pTop = (pillars.mind / 100) * maxR;
        var pRight = (pillars.capital / 100) * maxR;
        var pBot = (pillars.body / 100) * maxR;
        var pLeft = (pillars.soul / 100) * maxR;

        rCtx.fillStyle = 'rgba(0, 255, 102, 0.26)';
        rCtx.strokeStyle = '#00ff66';
        rCtx.lineWidth = 3;
        rCtx.beginPath();
        rCtx.moveTo(cx, cy - pTop);
        rCtx.lineTo(cx + pRight, cy);
        rCtx.lineTo(cx, cy + pBot);
        rCtx.lineTo(cx - pLeft, cy);
        rCtx.closePath();
        rCtx.fill();
        rCtx.stroke();

        // Axis labels
        rCtx.font = 'bold 17px monospace';
        rCtx.textAlign = 'center';
        rCtx.fillStyle = '#00e5ff'; rCtx.fillText('MIND', cx, cy - maxR - 12);
        rCtx.fillStyle = '#00ff66'; rCtx.fillText('BODY', cx, cy + maxR + 22);
        rCtx.fillStyle = '#d500f9'; rCtx.fillText('SOUL', cx - maxR - 22, cy + 5);
        rCtx.fillStyle = '#ffaa00'; rCtx.fillText('CAP', cx + maxR + 22, cy + 5);
      }

      function drawSoulGauge() {
        var score = computeMasterSoulScore();
        var w = gaugeCanvas.width;
        var h = gaugeCanvas.height;
        gCtx.clearRect(0, 0, w, h);

        var cx = w * 0.5;
        var cy = h * 0.5;
        var r = 108;

        gCtx.lineWidth = 14;
        gCtx.strokeStyle = 'rgba(255, 255, 255, 0.08)';
        gCtx.beginPath();
        gCtx.arc(cx, cy, r, 0.75 * Math.PI, 2.25 * Math.PI);
        gCtx.stroke();

        var endAngle = 0.75 * Math.PI + (score / 100.0) * (1.5 * Math.PI);
        var grad = gCtx.createLinearGradient(0, h, w, 0);
        grad.addColorStop(0, '#00e5ff');
        grad.addColorStop(0.5, '#00ff66');
        grad.addColorStop(1, '#d500f9');

        gCtx.strokeStyle = grad;
        gCtx.lineWidth = 14;
        gCtx.lineCap = 'round';
        gCtx.shadowColor = '#00ff66';
        gCtx.shadowBlur = 12;
        gCtx.beginPath();
        gCtx.arc(cx, cy, r, 0.75 * Math.PI, endAngle);
        gCtx.stroke();
        gCtx.shadowBlur = 0;

        var pctEl = document.getElementById('master-soul-percent');
        var statEl = document.getElementById('master-soul-status');
        if (pctEl) pctEl.textContent = score + '%';
        if (statEl) {
          if (score >= 90) statEl.innerHTML = '<span style="color:#00ff66;">★ 532nm TRANSCENDENT EQUILIBRIUM</span>';
          else if (score >= 75) statEl.innerHTML = '<span style="color:#00e5ff;">532nm GREEN COMMONS COHERENCE</span>';
          else statEl.innerHTML = '<span style="color:#ffaa00;">RECALIBRATION RECOMMENDED</span>';
        }
        drawSoulRadar();
        if (window.LumbrosGameBus.onSoulScoreUpdate) {
          window.LumbrosGameBus.onSoulScoreUpdate(score);
        }
      }

      function syncPillarsUI() {
        var valMind = document.getElementById('val-pillar-mind');
        var barMind = document.getElementById('bar-pillar-mind');
        var subMind = document.getElementById('sub-pillar-mind');
        var valBody = document.getElementById('val-pillar-body');
        var barBody = document.getElementById('bar-pillar-body');
        var subBody = document.getElementById('sub-pillar-body');
        var valSoul = document.getElementById('val-pillar-soul');
        var barSoul = document.getElementById('bar-pillar-soul');
        var subSoul = document.getElementById('sub-pillar-soul');
        var valCap = document.getElementById('val-pillar-capital');
        var barCap = document.getElementById('bar-pillar-capital');
        var subCap = document.getElementById('sub-pillar-capital');

        if (valMind) valMind.textContent = pillars.mind + '%';
        if (barMind) barMind.style.width = pillars.mind + '%';
        if (subMind) {
          var cogLoad = Math.max(5, 100 - pillars.mind);
          var ghz = (1.8 + (pillars.mind / 100) * 3.0).toFixed(1);
          subMind.textContent = 'Clarity: ' + (pillars.mind >= 80 ? 'Sharp' : (pillars.mind >= 60 ? 'Steady' : 'Clouded')) + ' • Load: ' + cogLoad + '% • Focus: ' + ghz + ' GHz';
        }

        if (valBody) valBody.textContent = pillars.body + '%';
        if (barBody) barBody.style.width = pillars.body + '%';
        if (subBody) {
          var hrs = (5.0 + (pillars.body / 100) * 3.4).toFixed(1);
          subBody.textContent = 'Vitality: ' + pillars.body + '% • Vagal: ' + (pillars.body >= 75 ? 'Calm' : 'Fatigued') + ' • Sleep: ' + hrs + ' hrs';
        }

        if (valSoul) valSoul.textContent = pillars.soul + '%';
        if (barSoul) barSoul.style.width = pillars.soul + '%';
        if (subSoul) {
          subSoul.textContent = '532nm lock: ' + pillars.soul + '% • Peace: ' + (pillars.soul >= 85 ? 'Deep' : (pillars.soul >= 65 ? 'Centered' : 'Seeking'));
        }

        if (valCap) valCap.textContent = pillars.capital + '%';
        if (barCap) barCap.style.width = pillars.capital + '%';
        if (subCap) {
          subCap.textContent = 'Trust index: ' + pillars.capital + '% • Sovereignty: ' + (pillars.capital >= 80 ? 'High' : 'Building');
        }

        // Sync sliders too
        var sF = document.getElementById('slider-focus'); if (sF) sF.value = pillars.mind;
        var sT = document.getElementById('slider-trust'); if (sT) sT.value = pillars.capital;
        var sG = document.getElementById('slider-green'); if (sG) sG.value = pillars.soul;
        var sTi = document.getElementById('slider-time'); if (sTi) sTi.value = pillars.body;
        var lF = document.getElementById('slider-focus-val'); if (lF) lF.textContent = pillars.mind + '%';
        var lT = document.getElementById('slider-trust-val'); if (lT) lT.textContent = pillars.capital + '%';
        var lG = document.getElementById('slider-green-val'); if (lG) lG.textContent = pillars.soul + '%';
        var lTi = document.getElementById('slider-time-val'); if (lTi) lTi.textContent = pillars.body + '%';

        drawSoulGauge();
      }

      window.adjustSoulCalculator = function(dM, dB, dS, dC) {
        pillars.mind = Math.min(100, Math.max(10, pillars.mind + dM));
        pillars.body = Math.min(100, Math.max(10, pillars.body + dB));
        pillars.soul = Math.min(100, Math.max(10, pillars.soul + dS));
        pillars.capital = Math.min(100, Math.max(10, pillars.capital + dC));
        syncPillarsUI();
      };
      window.LumbrosGameBus.getSoulScore = computeMasterSoulScore;

      var sFocus = document.getElementById('slider-focus');
      var sTrust = document.getElementById('slider-trust');
      var sGreen = document.getElementById('slider-green');
      var sTime = document.getElementById('slider-time');

      if (sFocus) sFocus.addEventListener('input', function() { pillars.mind = parseInt(sFocus.value, 10); syncPillarsUI(); });
      if (sTrust) sTrust.addEventListener('input', function() { pillars.capital = parseInt(sTrust.value, 10); syncPillarsUI(); });
      if (sGreen) sGreen.addEventListener('input', function() { pillars.soul = parseInt(sGreen.value, 10); syncPillarsUI(); });
      if (sTime) sTime.addEventListener('input', function() { pillars.body = parseInt(sTime.value, 10); syncPillarsUI(); });

      var recalBtn = document.getElementById('btn-recalibrate-soul');
      if (recalBtn) recalBtn.addEventListener('click', function() {
        pillars.mind = 92; pillars.body = 90; pillars.soul = 98; pillars.capital = 94;
        currentWavelength = 532;
        syncPillarsUI();
      });

      var resetBtn = document.getElementById('btn-reset-soul');
      if (resetBtn) resetBtn.addEventListener('click', function() {
        pillars.mind = 80; pillars.body = 75; pillars.soul = 85; pillars.capital = 80;
        syncPillarsUI();
      });

      var copyBtn = document.getElementById('btn-copy-soul-report');
      if (copyBtn) copyBtn.addEventListener('click', function() {
        var score = computeMasterSoulScore();
        var summary = 'LUMBROS.ME ENTIRE SOUL CALCULATOR SNAPSHOT\\nEquilibrium: ' + score + '% (' + rxLabel + ')\\nMind: ' + pillars.mind + '% | Body: ' + pillars.body + '% | Soul: ' + pillars.soul + '% | Life Capital: ' + pillars.capital + '%';
        if (navigator.clipboard) {
          navigator.clipboard.writeText(summary).then(function() {
            copyBtn.textContent = '✔ COPIED!';
            setTimeout(function() { copyBtn.textContent = '📋 COPY SNAPSHOT'; }, 1800);
          }).catch(function() {});
        }
      });

      // FIXED SIGHT PRESCRIPTION SYNC! Connects to Step 02 (.acuity-node-btn & #acuity-analog-slider)
      function syncRxFromGauge(gVal) {
        var rxBadge = document.getElementById('soul-rx-factor');
        if (gVal >= 92) {
          rxMultiplier = 1.04; rxLabel = '20/10 [HYPER-ACUITY +4%]';
        } else if (gVal <= 20) {
          rxMultiplier = 0.96; rxLabel = '20/200 [HIGH-CONTRAST SHIELD]';
        } else {
          rxMultiplier = 1.00; rxLabel = '20/20 [OPTIMAL 1.00x]';
        }
        if (rxBadge) rxBadge.textContent = rxLabel;
        drawSoulGauge();
      }

      var acuityBtns = document.querySelectorAll('.acuity-node-btn');
      acuityBtns.forEach(function(ab) {
        ab.addEventListener('click', function() {
          syncRxFromGauge(parseInt(ab.getAttribute('data-gauge') || '75', 10));
        });
      });
      var acuitySlider = document.getElementById('acuity-analog-slider');
      if (acuitySlider) {
        acuitySlider.addEventListener('input', function() {
          syncRxFromGauge(parseInt(acuitySlider.value, 10));
        });
      }

      syncPillarsUI();
    })();


    // PART C: BONUS SHADERTOY 3D WORLD-SHADING STUDIO (WITH SCROLL-TO-WARP & CUSTOM PIC WRAP)
    (function initShadertoyBonusStudio() {
      var canvas = document.getElementById('shadertoy-world-canvas');
      if (!canvas) return;
      var ctx = canvas.getContext('2d');
      if (!ctx) return;

      var currentMode = 'sphere_3d';
      var currentWavelength = 532;
      var eulerPhase = 1.57;
      var dimensionWarp = 3.2;
      var waveFreq = 8.0;
      var rotSpeed = 1.2;
      var rotAngleY = 0;
      var rotAngleX = 0.2;
      var isDragging = false;
      var lastMouseX = 0;
      var lastMouseY = 0;
      var animTime = 0;
      var bonusCustomImg = null;

      var spectralTable = {
        660: [255, 23, 68], 630: [255, 87, 34], 600: [255, 145, 0],
        580: [255, 196, 0], 560: [198, 255, 0], 532: [0, 255, 102],
        515: [0, 230, 118], 495: [0, 229, 255], 470: [41, 121, 255],
        440: [101, 31, 255], 420: [213, 0, 249], 410: [255, 64, 129]
      };

      canvas.addEventListener('mousedown', function(e) {
        isDragging = true; lastMouseX = e.clientX; lastMouseY = e.clientY;
        canvas.style.cursor = 'grabbing';
      });
      window.addEventListener('mouseup', function() { isDragging = false; canvas.style.cursor = 'grab'; });
      window.addEventListener('mousemove', function(e) {
        if (!isDragging) return;
        rotAngleY += (e.clientX - lastMouseX) * 0.008;
        rotAngleX += (e.clientY - lastMouseY) * 0.008;
        lastMouseX = e.clientX; lastMouseY = e.clientY;
      });

      // FIXED: Working Scroll-to-Warp wheel handler!
      canvas.addEventListener('wheel', function(e) {
        e.preventDefault();
        dimensionWarp = Math.max(3.0, Math.min(4.5, dimensionWarp + (e.deltaY > 0 ? -0.1 : 0.1)));
        var sWarp = document.getElementById('slider-shader-warp');
        var lbl = document.getElementById('slider-shader-warp-val');
        var dmHud = document.getElementById('telemetry-dim-factor');
        if (sWarp) sWarp.value = Math.round(dimensionWarp * 10);
        if (lbl) lbl.textContent = dimensionWarp.toFixed(2) + 'D';
        if (dmHud) dmHud.textContent = dimensionWarp.toFixed(2) + 'D HYPER-SURFACE';
      }, { passive: false });

      // Custom Picture Upload onto Bonus Studio Globe!
      var bonusFileInput = document.getElementById('bonus-world-file');
      var bonusClearBtn = document.getElementById('btn-clear-bonus-pic');
      if (bonusFileInput) {
        bonusFileInput.addEventListener('change', function(e) {
          if (e.target.files) {
            if (e.target.files.length > 0) {
              var reader = new FileReader();
              reader.onload = function(evt) {
                var img = new Image();
                img.onload = function() {
                  bonusCustomImg = img;
                  if (bonusClearBtn) bonusClearBtn.style.display = 'inline-block';
                };
                img.src = evt.target.result;
              };
              reader.readAsDataURL(e.target.files[0]);
            }
          }
        });
      }
      if (bonusClearBtn) {
        bonusClearBtn.addEventListener('click', function() {
          bonusCustomImg = null;
          if (bonusFileInput) bonusFileInput.value = '';
          bonusClearBtn.style.display = 'none';
        });
      }

      function renderShaderWorld() {
        requestAnimationFrame(renderShaderWorld);
        animTime += 0.02 * rotSpeed;
        rotAngleY += 0.005 * rotSpeed;

        var w = canvas.width;
        var h = canvas.height;
        ctx.clearRect(0, 0, w, h);

        var cx = w * 0.5;
        var cy = h * 0.5;
        var sphereRadius = Math.min(w, h) * 0.36;

        ctx.fillStyle = '#010408';
        ctx.fillRect(0, 0, w, h);

        var activeRgb = [0, 255, 102];
        if (currentWavelength === 'rainbow') {
          activeRgb = [
            Math.round(128 + 127 * Math.sin(animTime)),
            Math.round(128 + 127 * Math.sin(animTime + 2.09)),
            Math.round(128 + 127 * Math.sin(animTime + 4.18))
          ];
        } else if (currentWavelength === 'monochrome') {
          activeRgb = [240, 245, 255];
        } else if (spectralTable[currentWavelength]) {
          activeRgb = spectralTable[currentWavelength];
        }
        var rgbStr = activeRgb[0] + ', ' + activeRgb[1] + ', ' + activeRgb[2];

        var coronaGrad = ctx.createRadialGradient(cx, cy, sphereRadius * 0.85, cx, cy, sphereRadius * 1.55);
        coronaGrad.addColorStop(0, 'rgba(' + rgbStr + ', 0.35)');
        coronaGrad.addColorStop(0.6, 'rgba(' + rgbStr + ', 0.12)');
        coronaGrad.addColorStop(1, 'rgba(0, 0, 0, 0)');
        ctx.fillStyle = coronaGrad;
        ctx.beginPath(); ctx.arc(cx, cy, sphereRadius * 1.55, 0, Math.PI * 2); ctx.fill();

        ctx.save();
        ctx.beginPath(); ctx.arc(cx, cy, sphereRadius, 0, Math.PI * 2); ctx.clip();

        if (bonusCustomImg) {
          // Scroll uploaded custom image horizontally across rotating globe
          var imgW = sphereRadius * 2.4;
          var imgH = sphereRadius * 2.1;
          var scrollX = ((rotAngleY * 45) % imgW);
          if (scrollX < 0) scrollX += imgW;
          ctx.drawImage(bonusCustomImg, cx - sphereRadius - scrollX, cy - sphereRadius, imgW, imgH);
          ctx.drawImage(bonusCustomImg, cx - sphereRadius - scrollX + imgW, cy - sphereRadius, imgW, imgH);
          // Apply 12-spectrum tint + spherical lighting vignette
          var tintGrad = ctx.createRadialGradient(cx - sphereRadius * 0.3, cy - sphereRadius * 0.3, sphereRadius * 0.1, cx, cy, sphereRadius);
          tintGrad.addColorStop(0, 'rgba(' + rgbStr + ', 0.18)');
          tintGrad.addColorStop(0.7, 'rgba(' + rgbStr + ', 0.35)');
          tintGrad.addColorStop(1, 'rgba(1, 5, 12, 0.82)');
          ctx.fillStyle = tintGrad;
          ctx.fillRect(cx - sphereRadius, cy - sphereRadius, sphereRadius * 2, sphereRadius * 2);
        } else {
          var sphereGrad = ctx.createRadialGradient(cx - sphereRadius * 0.3, cy - sphereRadius * 0.3, sphereRadius * 0.1, cx, cy, sphereRadius);
          sphereGrad.addColorStop(0, 'rgba(' + Math.min(255, activeRgb[0] + 80) + ', ' + Math.min(255, activeRgb[1] + 80) + ', ' + Math.min(255, activeRgb[2] + 80) + ', 0.95)');
          sphereGrad.addColorStop(0.5, 'rgba(' + activeRgb[0] + ', ' + activeRgb[1] + ', ' + activeRgb[2] + ', 0.75)');
          sphereGrad.addColorStop(0.85, 'rgba(' + Math.floor(activeRgb[0] * 0.4) + ', ' + Math.floor(activeRgb[1] * 0.4) + ', ' + Math.floor(activeRgb[2] * 0.4) + ', 0.85)');
          sphereGrad.addColorStop(1, '#02060c');
          ctx.fillStyle = sphereGrad;
          ctx.fillRect(cx - sphereRadius, cy - sphereRadius, sphereRadius * 2, sphereRadius * 2);
        }

        if (currentMode === 'sphere_3d') {
          ctx.strokeStyle = 'rgba(255, 255, 255, 0.22)';
          ctx.lineWidth = 1;
          for (var lat = -60; lat <= 60; lat += 20) {
            var latRad = (lat * Math.PI) / 180;
            var latY = cy + Math.sin(latRad) * sphereRadius * Math.cos(rotAngleX);
            var latRx = Math.cos(latRad) * sphereRadius;
            var latRy = latRx * 0.32 * Math.sin(rotAngleX);
            ctx.beginPath(); ctx.ellipse(cx, latY, latRx, Math.abs(latRy) + 1, 0, 0, Math.PI * 2); ctx.stroke();
          }
          for (var lon = 0; lon < 12; lon++) {
            var lonAngle = rotAngleY + (lon * Math.PI) / 6;
            ctx.strokeStyle = lon % 2 === 0 ? 'rgba(' + rgbStr + ', 0.4)' : 'rgba(255, 255, 255, 0.14)';
            ctx.beginPath(); ctx.ellipse(cx, cy, Math.abs(Math.cos(lonAngle) * sphereRadius), sphereRadius, 0, 0, Math.PI * 2); ctx.stroke();
          }
        } else if (currentMode === 'euler_waves') {
          ctx.lineWidth = 2;
          for (var ring = 1; ring <= 14; ring++) {
            var rNorm = ring / 14.0;
            var standingAmp = Math.sin(eulerPhase + rNorm * waveFreq - animTime * 2.0);
            ctx.strokeStyle = 'rgba(' + rgbStr + ', ' + (0.15 + Math.abs(standingAmp) * 0.7) + ')';
            ctx.beginPath(); ctx.arc(cx, cy, rNorm * sphereRadius * (1.0 + standingAmp * 0.08), 0, Math.PI * 2); ctx.stroke();
          }
        } else if (currentMode === 'hyper_warp') {
          ctx.lineWidth = 1.5;
          var warpPower = dimensionWarp - 2.0;
          for (var hf = 0; hf < 16; hf++) {
            var hAngle = rotAngleY + (hf * Math.PI) / 8;
            var hRadius = sphereRadius * Math.pow((hf + 1) / 16.0, 1.0 / warpPower);
            ctx.strokeStyle = 'rgba(' + rgbStr + ', ' + (0.2 + 0.05 * hf) + ')';
            ctx.beginPath(); ctx.ellipse(cx, cy, hRadius, Math.abs(hRadius * 0.45 * Math.sin(hAngle)) + 1, hAngle, 0, Math.PI * 2); ctx.stroke();
          }
        } else if (currentMode === 'voronoi_net') {
          ctx.strokeStyle = 'rgba(' + rgbStr + ', 0.42)';
          ctx.lineWidth = 1.2;
          var vNodes = [];
          for (var vn = 0; vn < 24; vn++) {
            var vTheta = vn * 0.785 + rotAngleY;
            var vDist = sphereRadius * (0.25 + 0.65 * Math.sin(vn * 1.3));
            vNodes.push({ x: cx + Math.cos(vTheta) * vDist, y: cy + Math.sin(vTheta) * vDist * Math.cos(rotAngleX) });
          }
          for (var i = 0; i < vNodes.length; i++) {
            ctx.fillStyle = '#ffffff';
            ctx.beginPath(); ctx.arc(vNodes[i].x, vNodes[i].y, 2.5, 0, Math.PI * 2); ctx.fill();
            for (var j = i + 1; j < vNodes.length; j++) {
              var distSq = Math.pow(vNodes[i].x - vNodes[j].x, 2) + Math.pow(vNodes[i].y - vNodes[j].y, 2);
              if (distSq < 11000) {
                ctx.beginPath(); ctx.moveTo(vNodes[i].x, vNodes[i].y); ctx.lineTo(vNodes[j].x, vNodes[j].y); ctx.stroke();
              }
            }
          }
        }
        ctx.restore();

        // Outer Keplerian Photon Orbit Ring
        ctx.strokeStyle = 'rgba(' + rgbStr + ', 0.5)';
        ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.ellipse(cx, cy, sphereRadius * 1.32, sphereRadius * 0.42, 0.35, 0, Math.PI * 2); ctx.stroke();
        var orbAngle = animTime * 2.5;
        var ox = cx + Math.cos(orbAngle) * sphereRadius * 1.32 * Math.cos(0.35) - Math.sin(orbAngle) * sphereRadius * 0.42 * Math.sin(0.35);
        var oy = cy + Math.cos(orbAngle) * sphereRadius * 1.32 * Math.sin(0.35) + Math.sin(orbAngle) * sphereRadius * 0.42 * Math.cos(0.35);
        ctx.fillStyle = '#ffffff';
        ctx.shadowColor = 'rgb(' + rgbStr + ')';
        ctx.shadowBlur = 15;
        ctx.beginPath(); ctx.arc(ox, oy, 5, 0, Math.PI * 2); ctx.fill();
        ctx.shadowBlur = 0;
      }
      renderShaderWorld();

      var modeBtns = document.querySelectorAll('.shader-dim-btn');
      modeBtns.forEach(function(btn) {
        btn.addEventListener('click', function() {
          modeBtns.forEach(function(b) {
            b.classList.remove('active');
            b.style.background = 'rgba(0,229,255,0.15)'; b.style.borderColor = 'rgba(0,229,255,0.4)'; b.style.color = '#00e5ff';
          });
          btn.classList.add('active'); btn.style.background = '#00ff66'; btn.style.color = '#030912';
          currentMode = btn.getAttribute('data-mode');
        });
      });

      var swatchBtns = document.querySelectorAll('.shader-swatch-btn');
      swatchBtns.forEach(function(btn) {
        btn.addEventListener('click', function() {
          swatchBtns.forEach(function(b) { b.classList.remove('active'); b.style.border = '1px solid rgba(255,255,255,0.3)'; b.style.boxShadow = 'none'; });
          btn.classList.add('active'); btn.style.border = '2px solid #ffffff'; btn.style.boxShadow = '0 0 10px #00ff66';
          var wl = btn.getAttribute('data-wl');
          currentWavelength = (wl === 'rainbow' || wl === 'monochrome') ? wl : parseInt(wl, 10);
          var wlDisplay = document.getElementById('active-shader-wl-display');
          if (wlDisplay) wlDisplay.textContent = 'ACTIVE: ' + (currentWavelength === 532 ? '532nm EMERALD GREEN (CENTER ★)' : String(currentWavelength).toUpperCase());
        });
      });

      var sEuler = document.getElementById('slider-shader-euler');
      var sWarp = document.getElementById('slider-shader-warp');
      var sFreq = document.getElementById('slider-shader-freq');
      var sRot = document.getElementById('slider-shader-rot');
      if (sEuler) sEuler.addEventListener('input', function() { eulerPhase = parseInt(sEuler.value, 10) / 100.0; var l = document.getElementById('slider-shader-euler-val'); if (l) l.textContent = eulerPhase.toFixed(2) + ' rad'; });
      if (sWarp) sWarp.addEventListener('input', function() { dimensionWarp = parseInt(sWarp.value, 10) / 10.0; var l = document.getElementById('slider-shader-warp-val'); if (l) l.textContent = dimensionWarp.toFixed(2) + 'D'; });
      if (sFreq) sFreq.addEventListener('input', function() { waveFreq = parseInt(sFreq.value, 10); var l = document.getElementById('slider-shader-freq-val'); if (l) l.textContent = waveFreq.toFixed(1) + ' Hz'; });
      if (sRot) sRot.addEventListener('input', function() { rotSpeed = parseInt(sRot.value, 10) / 10.0; var l = document.getElementById('slider-shader-rot-val'); if (l) l.textContent = rotSpeed.toFixed(1) + 'x'; });

      var presetBtns = document.querySelectorAll('.shader-preset-btn');
      presetBtns.forEach(function(btn) {
        btn.addEventListener('click', function() {
          var preset = btn.getAttribute('data-preset');
          if (preset === 'emerald_earth') { currentMode = 'sphere_3d'; currentWavelength = 532; }
          else if (preset === 'euler_quantum') { currentMode = 'euler_waves'; currentWavelength = 495; }
          else if (preset === 'hyper_klein') { currentMode = 'hyper_warp'; currentWavelength = 420; }
          else if (preset === 'rainbow_prism') { currentMode = 'sphere_3d'; currentWavelength = 'rainbow'; }
          var sw = document.querySelector('.shader-swatch-btn[data-wl="' + currentWavelength + '"]'); if (sw) sw.click();
          var mb = document.querySelector('.shader-dim-btn[data-mode="' + currentMode + '"]'); if (mb) mb.click();
        });
      });

      var codeToggleBtn = document.getElementById('btn-toggle-shader-code');
      var codeDrawer = document.getElementById('shader-code-drawer');
      if (codeToggleBtn) if (codeDrawer) {
        codeToggleBtn.addEventListener('click', function() {
          var isHidden = codeDrawer.style.display === 'none';
          codeDrawer.style.display = isHidden ? 'block' : 'none';
          codeToggleBtn.textContent = isHidden ? '✕ HIDE GLSL SOURCE' : '</> VIEW GLSL MATHEMATICAL SOURCE';
        });
      }
    })();


    // =========================================================================
    // INTERACTIVE REAL-WORLD TECH LEVELS ENGINE (LEVELS 01 - 04)
    // UPGRADED: Payday Cycles, Custom ATM Transfers, 5 Authentic Store Weekly Flyers (30 Deals),
    // Category Filters, +/-/Remove Cart, Digital Receipt, Live Bills Optimizer & Dynamic Lvl 4!
    // =========================================================================
    (function initRealWorldLevelsEngine() {
      var levelStepBtns = document.querySelectorAll('.level-step-btn');
      var levelPanes = document.querySelectorAll('.level-content-pane');

      function switchLevel(levelNum) {
        levelStepBtns.forEach(function(b) {
          b.classList.remove('active');
          b.style.background = 'rgba(5,15,25,0.7)';
          b.style.borderColor = 'rgba(0,229,255,0.3)';
        });
        levelPanes.forEach(function(p) { p.style.display = 'none'; });

        var activeBtn = document.getElementById('level-step-btn-' + levelNum);
        var activePane = document.getElementById('level-pane-' + levelNum);
        if (activeBtn) {
          activeBtn.classList.add('active');
          activeBtn.style.background = 'rgba(0,255,102,0.15)';
          activeBtn.style.borderColor = '#00ff66';
        }
        if (activePane) activePane.style.display = 'block';
        updateLevel4Dashboard();
      }

      levelStepBtns.forEach(function(btn) {
        btn.addEventListener('click', function() { switchLevel(btn.getAttribute('data-level')); });
      });

      // ---- LEVEL 01: BANKING & ATM STATE ----
      var bankState = {
        payPeriod: 1,
        checking: 1420.00,
        savings: 5800.00,
        debt: 1650.00,
        debtApr: 24.9,
        savingsApy: 4.10,
        monthlyBurn: 2000.00,
        paycheckAllocated: false,
        feeDisputed: false,
        institution: 'chase',
        groceryTrips: 0,
        totalGrocerySaved: 0,
        billsOptimized: { rx: false, telecom: false, electric: false, subs: false },
        freedomClaimed: false
      };

      function addBankLog(msg) {
        var feed = document.getElementById('bank-terminal-feed');
        if (!feed) return;
        var row = document.createElement('div');
        row.innerHTML = msg;
        feed.insertBefore(row, feed.firstChild);
        while (feed.children.length > 12) feed.removeChild(feed.lastChild);
      }

      function updateBankUI() {
        var chkEl = document.getElementById('bank-checking-val');
        var savEl = document.getElementById('bank-savings-val');
        var dbtEl = document.getElementById('bank-debt-val');
        var rnwEl = document.getElementById('bank-runway-val');
        var apySub = document.getElementById('bank-savings-apy-sub');
        var aprSub = document.getElementById('bank-debt-apr-sub');
        var burnSub = document.getElementById('bank-burn-sub');
        var cycleLbl = document.getElementById('bank-cycle-label');
        var payStat = document.getElementById('bank-paycheck-status');
        var grocBal = document.getElementById('grocery-bank-balance-pill');

        if (chkEl) chkEl.textContent = '$' + bankState.checking.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
        if (savEl) savEl.textContent = '$' + bankState.savings.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
        if (grocBal) grocBal.textContent = 'CHECKING: $' + bankState.checking.toFixed(2);
        if (cycleLbl) cycleLbl.textContent = 'PAY PERIOD: #' + (bankState.payPeriod < 10 ? '0' : '') + bankState.payPeriod;

        if (apySub) {
          var moYield = (bankState.savings * (bankState.savingsApy / 100.0)) / 12.0;
          apySub.textContent = 'Earning +$' + moYield.toFixed(2) + '/mo at ' + bankState.savingsApy.toFixed(2) + '% APY';
        }
        if (dbtEl) {
          if (bankState.debt > 0.01) {
            dbtEl.textContent = '-$' + bankState.debt.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
            dbtEl.style.color = '#ff5555';
          } else {
            dbtEl.textContent = '$0.00 [DEBT FREE ★]';
            dbtEl.style.color = '#00ff66';
          }
        }
        if (aprSub) {
          var bleed = (bankState.debt * (bankState.debtApr / 100.0)) / 12.0;
          aprSub.textContent = bankState.debtApr.toFixed(1) + '% APR • Bleed: $' + bleed.toFixed(2) + '/mo';
        }
        if (rnwEl) {
          var runway = (bankState.checking + bankState.savings) / Math.max(400, bankState.monthlyBurn);
          rnwEl.textContent = runway.toFixed(1) + ' MONTHS';
        }
        if (burnSub) burnSub.textContent = 'Monthly burn: $' + Math.round(bankState.monthlyBurn).toLocaleString() + '/mo (optimize in Lv 3)';
        if (payStat) {
          if (bankState.paycheckAllocated) {
            payStat.textContent = '✔ PAYCHECK ALLOCATED (CLICK ADVANCE PAYDAY)';
            payStat.style.color = '#00e5ff';
          } else {
            payStat.textContent = '+$2,850.00 READY TO ALLOCATE';
            payStat.style.color = '#00ff66';
          }
        }
        updateLevel4Dashboard();
      }

      var instSelect = document.getElementById('bank-institution-select');
      if (instSelect) {
        instSelect.addEventListener('change', function() {
          bankState.institution = instSelect.value;
          if (bankState.institution === 'credit_union') {
            bankState.savingsApy = 4.65;
            addBankLog('🏛️ Switched to First Community Credit Union (0 fees, 4.65% APY).');
          } else if (bankState.institution === 'sovereign_defi') {
            bankState.savingsApy = 5.10;
            addBankLog('⚡ Connected High-Yield Sovereign Treasury (5.10% APY compounding).');
          } else {
            bankState.savingsApy = 4.10;
            addBankLog('🏦 Connected Tier-1 Commercial Bank (4.10% APY).');
          }
          updateBankUI();
        });
      }

      // Advance to Next Bi-Weekly Payday!
      var btnNextPay = document.getElementById('btn-bank-next-payday');
      if (btnNextPay) {
        btnNextPay.addEventListener('click', function() {
          bankState.payPeriod++;
          bankState.paycheckAllocated = false;
          // Accrue half-month HYSA interest and half-month bills/rent
          var hysaGain = (bankState.savings * (bankState.savingsApy / 100.0)) / 24.0;
          var cardInterest = (bankState.debt * (bankState.debtApr / 100.0)) / 24.0;
          var halfBills = bankState.monthlyBurn * 0.5;
          bankState.savings += hysaGain;
          bankState.debt += cardInterest;
          bankState.checking = Math.max(0, bankState.checking - halfBills);
          addBankLog('<span style="color:#00e5ff;">📅 PAY PERIOD #' + bankState.payPeriod + ':</span> Half-month rent/bills (-$' + halfBills.toFixed(0) + '), HYSA interest (+$' + hysaGain.toFixed(2) + '). Fresh +$2,850 paycheck ready to allocate!');
          updateBankUI();
        });
      }

      // Custom ATM Transfers
      function getCustomAmt() {
        var inp = document.getElementById('bank-custom-amount');
        var v = inp ? parseFloat(inp.value) : 0;
        if (isNaN(v) || v <= 0) return 0;
        return v;
      }

      var btnToSav = document.getElementById('btn-atm-to-savings');
      if (btnToSav) btnToSav.addEventListener('click', function() {
        var amt = getCustomAmt();
        if (amt <= 0 || amt > bankState.checking) { addBankLog('⚠️ Insufficient Checking funds for $' + amt.toFixed(2) + ' transfer.'); return; }
        bankState.checking -= amt; bankState.savings += amt;
        addBankLog('<span style="color:#00ff66;">⇄ ATM TRANSFER:</span> Moved $' + amt.toFixed(2) + ' Checking → High-Yield Savings.');
        updateBankUI();
      });

      var btnToChk = document.getElementById('btn-atm-to-checking');
      if (btnToChk) btnToChk.addEventListener('click', function() {
        var amt = getCustomAmt();
        if (amt <= 0 || amt > bankState.savings) { addBankLog('⚠️ Insufficient Savings funds for $' + amt.toFixed(2) + ' transfer.'); return; }
        bankState.savings -= amt; bankState.checking += amt;
        addBankLog('<span style="color:#00e5ff;">⇄ ATM TRANSFER:</span> Moved $' + amt.toFixed(2) + ' High-Yield Savings → Checking.');
        updateBankUI();
      });

      var btnPayDebt = document.getElementById('btn-atm-pay-debt');
      if (btnPayDebt) btnPayDebt.addEventListener('click', function() {
        var amt = Math.min(getCustomAmt(), bankState.debt);
        if (bankState.debt <= 0) { addBankLog('✔ Credit card balance is already $0.00!'); return; }
        if (amt <= 0 || amt > bankState.checking) { addBankLog('⚠️ Insufficient Checking funds for debt payment.'); return; }
        bankState.checking -= amt; bankState.debt = Math.max(0, bankState.debt - amt);
        addBankLog('<span style="color:#ffaa00;">💳 DEBT PAYMENT:</span> Paid $' + amt.toFixed(2) + ' toward Credit Card! Remaining: $' + bankState.debt.toFixed(2));
        if (window.adjustSoulCalculator) window.adjustSoulCalculator(2, 1, 3, 4);
        updateBankUI();
      });

      // Paycheck Action 1: Wipe Out Debt
      var btnKillDebt = document.getElementById('btn-bank-kill-debt');
      if (btnKillDebt) btnKillDebt.addEventListener('click', function() {
        if (bankState.paycheckAllocated) { addBankLog('ℹ️ Paycheck #' + bankState.payPeriod + ' already allocated! Click ADVANCE TO NEXT PAYDAY for your next deposit.'); return; }
        bankState.paycheckAllocated = true;
        var payAmt = Math.min(2850, bankState.debt);
        bankState.debt = Math.max(0, bankState.debt - payAmt);
        var remainder = 2850 - payAmt;
        bankState.checking += remainder;
        addBankLog('<span style="color:#00ff66;">✔ PAYCHECK #' + bankState.payPeriod + ' ALLOCATED:</span> Paid $' + payAmt.toFixed(2) + ' to clear card debt, deposited $' + remainder.toFixed(2) + ' into Checking!');
        if (window.adjustSoulCalculator) window.adjustSoulCalculator(6, 5, 8, 10);
        updateBankUI();
      });

      // Paycheck Action 2: Balanced 50/30/20
      var btnSplitStrat = document.getElementById('btn-bank-split-strategy');
      if (btnSplitStrat) btnSplitStrat.addEventListener('click', function() {
        if (bankState.paycheckAllocated) { addBankLog('ℹ️ Paycheck #' + bankState.payPeriod + ' already allocated! Click ADVANCE TO NEXT PAYDAY for your next deposit.'); return; }
        bankState.paycheckAllocated = true;
        var debtPay = Math.min(850, bankState.debt);
        bankState.debt = Math.max(0, bankState.debt - debtPay);
        bankState.savings += 1000;
        bankState.checking += (2850 - 1000 - debtPay);
        addBankLog('<span style="color:#00e5ff;">⚖️ BALANCED PAYCHECK #' + bankState.payPeriod + ':</span> +$1,000 Savings, -$' + debtPay.toFixed(2) + ' Debt, +$' + (1850 - debtPay).toFixed(2) + ' Checking.');
        if (window.adjustSoulCalculator) window.adjustSoulCalculator(5, 4, 6, 7);
        updateBankUI();
      });

      // Paycheck Action 3: AI Fee Waiver & APR Negotiator
      var btnAiDispute = document.getElementById('btn-bank-ai-dispute');
      if (btnAiDispute) btnAiDispute.addEventListener('click', function() {
        if (bankState.feeDisputed) { addBankLog('✔ AI Negotiator already waived your fee and locked 13.9% APR!'); return; }
        bankState.feeDisputed = true;
        bankState.checking += 35.00;
        bankState.debtApr = 13.9;
        addBankLog('<span style="color:#ffaa00;">🤖 AI NEGOTIATOR WIN:</span> Refunded $35.00 bank fee to Checking &amp; slashed Card APR from 24.9% → 13.9%!');
        if (window.adjustSoulCalculator) window.adjustSoulCalculator(5, 2, 5, 6);
        updateBankUI();
      });

      // ---- LEVEL 02: 5 AUTHENTIC LOCAL BRAND GROCERY STORES & WEEKLY CIRCULARS ----
      var storeCatalogs = {
        kroger: {
          title: 'KROGER SUPERMARKET // THIS WEEK\\'S DIGITAL COUPON MEGA-EVENT',
          sub: 'Clip Kroger Digital Coupons & earn 2x Fuel Points! Stay under your $75 weekly budget.',
          perk: '★ STORE PERK: 2x FUEL POINTS + DIGITAL CLIP',
          items: [
            { id: 'kr_avo', cat: 'produce', badge: 'SAVE $2.50', icon: '🥑', name: 'Simple Truth Organic Avocados (4-ct)', desc: 'Heart-healthy fats • 532nm chlorophyll rich', sale: 2.49, reg: 4.99, vit: 7 },
            { id: 'kr_sal', cat: 'protein', badge: 'SAVE $4.00/lb', icon: '🐟', name: 'Wild Alaskan Sockeye Salmon (1 lb)', desc: 'High Omega-3 DHA/EPA for brain & heart focus', sale: 7.99, reg: 11.99, vit: 10 },
            { id: 'kr_mlk', cat: 'pantry', badge: 'MEGA DEAL', icon: '🥛', name: 'Kroger Pasture Milk or Oatmilk (Gal)', desc: 'Vitamin D3 + Calcium family staple', sale: 3.29, reg: 5.79, vit: 5 },
            { id: 'kr_grn', cat: 'produce', badge: '2 FOR $3.00', icon: '🥦', name: 'Fresh Broccoli Crowns & Baby Spinach', desc: '532nm phytonutrients, folate & clean fiber', sale: 1.50, reg: 2.99, vit: 8 },
            { id: 'kr_ric', cat: 'pantry', badge: 'SAVE $3.50', icon: '🌾', name: 'Bulk Brown Jasmine Rice (5 lb Bag)', desc: '30-day low-glycemic family meal base', sale: 5.99, reg: 9.49, vit: 6 },
            { id: 'kr_dia', cat: 'family', badge: 'DIGITAL -$6', icon: '👶', name: 'Comforts Diapers & Sensitive Wipes Pack', desc: 'Essential household relief for working parents', sale: 15.99, reg: 21.99, vit: 4 }
          ]
        },
        trader_joes: {
          title: 'TRADER JOE\\'S // FEARLESS FLYER WEEKLY PICKS',
          sub: 'Curated clean-label favorites & specialty organics with zero artificial preservatives.',
          perk: '★ STORE PERK: CLEAN INGREDIENTS + NO MEMBERSHIP FEE',
          items: [
            { id: 'tj_man', cat: 'protein', badge: 'FAN FAVORITE', icon: '🍊', name: 'TJ\\'s Mandarin Orange Chicken + Veggies', desc: '15-minute weeknight family dinner savior', sale: 4.99, reg: 7.49, vit: 6 },
            { id: 'tj_kal', cat: 'produce', badge: '532nm GREEN', icon: '🥬', name: 'Organic Tuscan Kale & Cruciferous Crunch', desc: 'Crisp antioxidant salad base for 4 lunches', sale: 2.69, reg: 4.29, vit: 9 },
            { id: 'tj_srd', cat: 'pantry', badge: 'FRESH BAKED', icon: '🍞', name: 'San Francisco Style Sourdough Boule', desc: 'Slow-fermented gut-friendly artisan loaf', sale: 3.49, reg: 5.49, vit: 5 },
            { id: 'tj_egg', cat: 'protein', badge: 'PASTURE RAISED', icon: '🥚', name: 'Pasture-Raised Organic Eggs (Dozen)', desc: 'Deep amber yolks rich in choline & B12', sale: 4.49, reg: 6.99, vit: 8 },
            { id: 'tj_ber', cat: 'produce', badge: 'ANTIOXIDANT', icon: '🫐', name: 'Wild Boreal Blueberries (Frozen 2 lb)', desc: 'Brain-boosting anthocyanins for smoothies', sale: 4.29, reg: 6.49, vit: 9 },
            { id: 'tj_sop', cat: 'family', badge: 'BOTANICAL', icon: '🧼', name: 'Tea Tree & Eucalyptus Household Pack', desc: 'Non-toxic plant-based bath & kitchen care', sale: 5.99, reg: 8.99, vit: 5 }
          ]
        },
        aldi: {
          title: 'ALDI // WEEKLY RED-HOT SAVER & ALDI FINDS CIRCULAR',
          sub: 'Ultra-lean pricing designed to stretch every paycheck dollar without sacrificing nutrition.',
          perk: '★ STORE PERK: LOWEST BASKET COST + QUARTER CART',
          items: [
            { id: 'al_chk', cat: 'protein', badge: 'HOT DEAL', icon: '🍗', name: 'NeverAny! Antibiotic-Free Chicken (3 lb)', desc: 'Clean lean protein for 5 family dinners', sale: 7.49, reg: 12.99, vit: 8 },
            { id: 'al_avo', cat: 'produce', badge: '59¢ EACH', icon: '🥑', name: 'Fresh Hass Avocados (6-Pack Bag)', desc: 'Unbeatable weekly produce circular price', sale: 3.49, reg: 6.99, vit: 7 },
            { id: 'al_oat', cat: 'pantry', badge: 'STAPLE DEAL', icon: '🥣', name: 'Simply Nature Organic Rolled Oats (42oz)', desc: 'Heart-healthy slow-burn breakfast for a month', sale: 3.19, reg: 5.49, vit: 7 },
            { id: 'al_yog', cat: 'pantry', badge: 'SAVE $2.20', icon: '🥄', name: 'Friendly Farms Plain Greek Yogurt (32oz)', desc: 'Live probiotics + 18g protein per serving', sale: 3.69, reg: 5.89, vit: 7 },
            { id: 'al_spn', cat: 'produce', badge: '532nm DEAL', icon: '🌿', name: 'Organic Baby Spinach Clamshell (16 oz)', desc: 'Magnesium, iron & chlorophyll powerhouse', sale: 2.89, reg: 4.99, vit: 9 },
            { id: 'al_pap', cat: 'family', badge: 'BULK SAVER', icon: '🧻', name: 'Boulder Mega Paper Towels & Laundry Pack', desc: 'Essential home paper & detergent bundle', sale: 11.49, reg: 17.99, vit: 4 }
          ]
        },
        whole_foods: {
          title: 'WHOLE FOODS MARKET // PRIME 532nm ORGANIC WEEKLY SPECIALS',
          sub: 'Extra 10% off yellow-tag Prime deals on wild-caught seafood, regenerative farms & clean wellness.',
          perk: '★ STORE PERK: PRIME -10% + ZERO SYNTHETIC DYES',
          items: [
            { id: 'wf_sal', cat: 'protein', badge: 'PRIME -$5/lb', icon: '🐟', name: 'Wild-Caught King Salmon Fillet (1 lb)', desc: 'Sustainably harvested ocean Omega-3s', sale: 10.99, reg: 15.99, vit: 11 },
            { id: 'wf_grn', cat: 'produce', badge: '532nm ELITE', icon: '🥗', name: '365 Organic Power Greens & Micro-Sprouts', desc: 'Peak 532nm photobiological cellular nutrition', sale: 3.99, reg: 6.49, vit: 10 },
            { id: 'wf_ber', cat: 'produce', badge: 'PRIME 25% OFF', icon: '🍓', name: 'Local Organic Strawberries & Blackberries', desc: 'Pesticide-free low-sugar polyphenols', sale: 4.49, reg: 6.99, vit: 8 },
            { id: 'wf_oil', cat: 'pantry', badge: 'SAVE $4.50', icon: '🫒', name: 'Cold-Pressed Greek Extra Virgin Olive Oil', desc: 'High-polyphenol Mediterranean longevity oil', sale: 9.49, reg: 13.99, vit: 9 },
            { id: 'wf_kef', cat: 'pantry', badge: 'PROBIOTIC', icon: '🥛', name: 'Grass-Fed Organic A2 Kefir (32 oz)', desc: '12 live cultures for gut-brain vagal calm', sale: 4.29, reg: 6.29, vit: 8 },
            { id: 'wf_vit', cat: 'family', badge: 'WELLNESS -20%', icon: '✨', name: 'Whole Body Magnesium Glycinate & Herbal Tea', desc: 'Evening nervous-system recovery & deep sleep', sale: 11.99, reg: 15.99, vit: 9 }
          ]
        },
        meijer: {
          title: 'MEIJER // mPERKS WEEKLY CIRCULAR & MIDWEST FARM HARVEST',
          sub: 'Stack mPerks digital coupons + Ten for $10 Mix-and-Match fresh produce & family bulk packs.',
          perk: '★ STORE PERK: mPERKS REWARDS + LOCAL FARM FRESH',
          items: [
            { id: 'mj_app', cat: 'produce', badge: 'MICHIGAN GROWN', icon: '🍎', name: 'Honeycrisp Local Orchard Apples (3 lb)', desc: 'Crisp Midwest harvest directly from local farms', sale: 3.99, reg: 6.99, vit: 8 },
            { id: 'mj_trky', cat: 'protein', badge: 'BOGO 50% OFF', icon: '🥩', name: 'True Goodness Organic Ground Turkey (2 lb)', desc: 'Lean versatile protein for chilis & meal prep', sale: 6.99, reg: 10.99, vit: 8 },
            { id: 'mj_bro', cat: 'produce', badge: '10 FOR $10', icon: '🥦', name: 'Fresh Green Beans, Peppers & Broccoli Mix', desc: 'Vibrant 532nm stir-fry harvest bundle', sale: 2.00, reg: 4.50, vit: 9 },
            { id: 'mj_chz', cat: 'pantry', badge: 'mPERKS -$2', icon: '🧀', name: 'Aged Cheddar & Mozzarella Family Pack', desc: 'Calcium-rich snacks for school lunches', sale: 3.49, reg: 5.49, vit: 5 },
            { id: 'mj_pas', cat: 'pantry', badge: 'SAVE $2.50', icon: '🍝', name: 'Organic Chickpea Pasta + Marinara Bundle', desc: 'High-protein plant-based dinner in 10 min', sale: 4.49, reg: 6.99, vit: 7 },
            { id: 'mj_fam', cat: 'family', badge: 'mPERKS -$5', icon: '🧺', name: 'Family Laundry, Dish & Baby Wipes Mega Kit', desc: 'Bulk household savings for busy families', sale: 13.99, reg: 19.99, vit: 4 }
          ]
        }
      };

      var currentStore = 'kroger';
      var activeCategory = 'all';
      var groceryCart = []; // [{id, name, sale, reg, vit, qty}]
      var weeklyBudget = 75.00;

      function renderStoreDealsCatalog() {
        var catalogEl = document.getElementById('weekly-deals-catalog');
        if (!catalogEl) return;
        var store = storeCatalogs[currentStore] || storeCatalogs.kroger;

        var hl = document.getElementById('grocery-store-headline');
        var sub = document.getElementById('grocery-store-sub');
        var perk = document.getElementById('grocery-store-perk-badge');
        if (hl) hl.textContent = store.title;
        if (sub) sub.textContent = store.sub;
        if (perk) perk.textContent = store.perk;

        var html = '';
        for (var i = 0; i < store.items.length; i++) {
          var item = store.items[i];
          if (activeCategory !== 'all') {
            if (item.cat !== activeCategory) continue;
          }
          var inCart = null;
          for (var c = 0; c < groceryCart.length; c++) {
            if (groceryCart[c].id === item.id) { inCart = groceryCart[c]; break; }
          }
          var btnLabel = inCart ? ('✔ IN CART (x' + inCart.qty + ') — ADD +1 ($' + item.sale.toFixed(2) + ')') : ('✂️ CLIP COUPON & ADD (+$' + item.sale.toFixed(2) + ')');
          var btnBg = inCart ? 'rgba(0,255,102,0.28)' : 'rgba(0,229,255,0.14)';
          var btnBdr = inCart ? '#00ff66' : '#00e5ff';

          html += '<div class="deal-card" style="background:rgba(5,15,25,0.8); border:1px solid rgba(0,255,102,0.25); border-radius:6px; padding:12px; display:flex; flex-direction:column; justify-content:space-between;">' +
            '<div>' +
              '<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">' +
                '<span style="background:rgba(0,255,102,0.16); color:#00ff66; font-size:0.64rem; font-weight:800; padding:2px 6px; border-radius:3px;">' + item.badge + '</span>' +
                '<span style="color:#8ce4a7; font-size:0.68rem; text-decoration:line-through;">$' + item.reg.toFixed(2) + ' Reg</span>' +
              '</div>' +
              '<div style="color:#ffffff; font-weight:800; font-size:0.84rem; margin-bottom:3px;">' + item.icon + ' ' + item.name + '</div>' +
              '<div style="font-size:0.7rem; color:#a0f0c0; line-height:1.35; margin-bottom:10px;">' + item.desc + ' • <strong style="color:#00ff66;">Sale: $' + item.sale.toFixed(2) + '</strong></div>' +
            '</div>' +
            '<button type="button" class="btn-clip-deal" data-item-id="' + item.id + '" style="background:' + btnBg + '; border:1px solid ' + btnBdr + '; color:#ffffff; font-size:0.71rem; font-weight:800; padding:6px 10px; border-radius:4px; cursor:pointer; transition:all 0.2s ease;">' +
              btnLabel +
            '</button>' +
          '</div>';
        }
        catalogEl.innerHTML = html;

        // Bind newly rendered deal buttons
        var dealBtns = catalogEl.querySelectorAll('.btn-clip-deal');
        dealBtns.forEach(function(btn) {
          btn.addEventListener('click', function() {
            var itemId = btn.getAttribute('data-item-id');
            var foundItem = null;
            for (var k = 0; k < store.items.length; k++) {
              if (store.items[k].id === itemId) { foundItem = store.items[k]; break; }
            }
            if (!foundItem) return;
            addItemToCart(foundItem);
          });
        });
      }

      function addItemToCart(item) {
        var existing = null;
        for (var i = 0; i < groceryCart.length; i++) {
          if (groceryCart[i].id === item.id) { existing = groceryCart[i]; break; }
        }
        if (existing) {
          existing.qty++;
        } else {
          groceryCart.push({ id: item.id, name: item.name, sale: item.sale, reg: item.reg, vit: item.vit, qty: 1 });
        }
        var feed = document.getElementById('grocery-receipt-feed');
        if (feed) feed.innerHTML = '⟦ SCANNER ⟧ Clipped weekly deal for <strong>' + item.name + '</strong> (Save $' + (item.reg - item.sale).toFixed(2) + ' each)!';
        renderStoreDealsCatalog();
        updateGroceryCartUI();
      }

      function adjustCartQty(itemId, delta) {
        for (var i = 0; i < groceryCart.length; i++) {
          if (groceryCart[i].id === itemId) {
            groceryCart[i].qty += delta;
            if (groceryCart[i].qty <= 0) groceryCart.splice(i, 1);
            break;
          }
        }
        renderStoreDealsCatalog();
        updateGroceryCartUI();
      }

      function updateGroceryCartUI() {
        var countEl = document.getElementById('cart-item-count');
        var savEl = document.getElementById('cart-savings-display');
        var totEl = document.getElementById('cart-total-display');
        var listEl = document.getElementById('cart-items-list');
        var vitEl = document.getElementById('cart-vitality-score');
        var budFill = document.getElementById('grocery-budget-fill');
        var budStat = document.getElementById('grocery-budget-status');

        var totalSale = 0;
        var totalReg = 0;
        var totalQty = 0;
        var vitalitySum = 0;

        for (var i = 0; i < groceryCart.length; i++) {
          var g = groceryCart[i];
          totalSale += g.sale * g.qty;
          totalReg += g.reg * g.qty;
          totalQty += g.qty;
          vitalitySum += g.vit * Math.min(2, g.qty);
        }

        var totalSavings = Math.max(0, totalReg - totalSale);
        if (countEl) countEl.textContent = totalQty + ' Items';
        if (savEl) savEl.textContent = '-$' + totalSavings.toFixed(2);
        if (totEl) totEl.textContent = '$' + totalSale.toFixed(2);

        var budgetPct = Math.min(100, (totalSale / weeklyBudget) * 100);
        if (budFill) {
          budFill.style.width = budgetPct + '%';
          budFill.style.background = totalSale > weeklyBudget ? '#ff5555' : 'linear-gradient(90deg, #00ff66, #00e5ff)';
        }
        if (budStat) {
          if (totalSale > weeklyBudget) {
            budStat.textContent = 'OVER BUDGET BY $' + (totalSale - weeklyBudget).toFixed(2);
            budStat.style.color = '#ff6b6b';
          } else {
            budStat.textContent = '$' + (weeklyBudget - totalSale).toFixed(2) + ' REMAINING';
            budStat.style.color = '#00ff66';
          }
        }

        if (vitEl) {
          var vitScore = Math.min(100, 72 + vitalitySum);
          vitEl.textContent = vitScore + '% [' + (vitScore >= 90 ? '532nm RADIANT' : 'NUTRIENT DENSE') + ']';
        }

        if (listEl) {
          if (groceryCart.length === 0) {
            listEl.innerHTML = '<span style="color:#64748b;">Cart is empty. Click any weekly deal above to clip digital coupons and add items!</span>';
          } else {
            var rows = '';
            for (var j = 0; j < groceryCart.length; j++) {
              var it = groceryCart[j];
              rows += '<div style="display:flex; justify-content:space-between; align-items:center; padding:4px 0; border-bottom:1px dotted rgba(255,255,255,0.12); gap:8px;">' +
                '<span style="flex:1;">' + it.name + ' <strong style="color:#00e5ff;">x' + it.qty + '</strong></span>' +
                '<span style="color:#00ff66; font-weight:800;">$' + (it.sale * it.qty).toFixed(2) + '</span>' +
                '<span style="display:inline-flex; gap:4px;">' +
                  '<button type="button" class="cart-qty-btn" data-qty-id="' + it.id + '" data-delta="-1">-</button>' +
                  '<button type="button" class="cart-qty-btn" data-qty-id="' + it.id + '" data-delta="1">+</button>' +
                  '<button type="button" class="cart-qty-btn remove" data-qty-id="' + it.id + '" data-delta="-999">✕</button>' +
                '</span>' +
              '</div>';
            }
            listEl.innerHTML = rows;
            var qBtns = listEl.querySelectorAll('.cart-qty-btn');
            qBtns.forEach(function(qb) {
              qb.addEventListener('click', function() {
                adjustCartQty(qb.getAttribute('data-qty-id'), parseInt(qb.getAttribute('data-delta'), 10));
              });
            });
          }
        }
      }

      var storeSelect = document.getElementById('grocery-brand-select');
      if (storeSelect) {
        storeSelect.addEventListener('change', function() {
          currentStore = storeSelect.value;
          activeCategory = 'all';
          var catBtns = document.querySelectorAll('.grocery-cat-pill');
          catBtns.forEach(function(cb) { cb.classList.toggle('active', cb.getAttribute('data-cat') === 'all'); });
          renderStoreDealsCatalog();
          var feed = document.getElementById('grocery-receipt-feed');
          if (feed) feed.textContent = '⟦ CIRCULAR LOADED ⟧ Switched aisles to ' + storeCatalogs[currentStore].title + '.';
        });
      }

      var catBarBtns = document.querySelectorAll('.grocery-cat-pill');
      catBarBtns.forEach(function(cb) {
        cb.addEventListener('click', function() {
          catBarBtns.forEach(function(b) { b.classList.remove('active'); });
          cb.classList.add('active');
          activeCategory = cb.getAttribute('data-cat');
          renderStoreDealsCatalog();
        });
      });

      var btnClearCart = document.getElementById('btn-clear-grocery-cart');
      if (btnClearCart) btnClearCart.addEventListener('click', function() {
        groceryCart = [];
        renderStoreDealsCatalog();
        updateGroceryCartUI();
      });

      var btnCheckout = document.getElementById('btn-checkout-grocery');
      if (btnCheckout) btnCheckout.addEventListener('click', function() {
        if (groceryCart.length === 0) {
          var rf = document.getElementById('grocery-receipt-feed');
          if (rf) rf.textContent = '⚠️ CART IS EMPTY! Clip at least one weekly deal from the store circular first.';
          return;
        }
        var totalSale = 0, totalReg = 0, vitSum = 0;
        var itemLines = '';
        for (var i = 0; i < groceryCart.length; i++) {
          var g = groceryCart[i];
          totalSale += g.sale * g.qty;
          totalReg += g.reg * g.qty;
          vitSum += g.vit * g.qty;
          itemLines += '<div>' + g.qty + 'x ' + g.name + ' ........ $' + (g.sale * g.qty).toFixed(2) + '</div>';
        }
        var saved = Math.max(0, totalReg - totalSale);
        var pctSaved = Math.round((saved / Math.max(0.01, totalReg)) * 100);

        if (bankState.checking < totalSale) {
          var rf2 = document.getElementById('grocery-receipt-feed');
          if (rf2) rf2.innerHTML = '<span style="color:#ff5555;">⚠️ INSUFFICIENT CHECKING FUNDS ($' + bankState.checking.toFixed(2) + ')!</span> Go to Level 01 Bank to allocate paycheck or transfer from Savings.';
          return;
        }

        bankState.checking -= totalSale;
        bankState.groceryTrips++;
        bankState.totalGrocerySaved += saved;
        addBankLog('<span style="color:#00e5ff;">🛒 DEBIT PURCHASE (' + currentStore.toUpperCase() + '):</span> -$' + totalSale.toFixed(2) + ' (Coupons saved $' + saved.toFixed(2) + '!).');

        var receiptDiv = document.getElementById('grocery-digital-receipt');
        if (receiptDiv) {
          receiptDiv.className = 'digital-receipt-ticket';
          receiptDiv.style.display = 'block';
          receiptDiv.innerHTML =
            '<div style="color:#00ff66; font-weight:900; border-bottom:1px dashed rgba(0,255,102,0.4); padding-bottom:4px; margin-bottom:6px;">🧾 OFFICIAL DIGITAL RECEIPT // ' + storeCatalogs[currentStore].title + '</div>' +
            itemLines +
            '<div style="border-top:1px dashed rgba(0,255,102,0.4); margin-top:6px; padding-top:6px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:6px;">' +
              '<span>PAID FROM CHECKING: <strong style="color:#00e5ff;">$' + totalSale.toFixed(2) + '</strong></span>' +
              '<span>WEEKLY COUPONS SAVED: <strong style="color:#00ff66;">$' + saved.toFixed(2) + ' (' + pctSaved + '% OFF)</strong></span>' +
            '</div>';
        }

        var rf3 = document.getElementById('grocery-receipt-feed');
        if (rf3) rf3.innerHTML = '<span style="color:#00ff66; font-weight:900;">✔ CHECKOUT COMPLETE!</span> Saved $' + saved.toFixed(2) + ' with digital coupons. Body Vitality &amp; Life Capital boosted!';

        if (window.adjustSoulCalculator) window.adjustSoulCalculator(4, Math.min(12, Math.max(5, Math.round(vitSum / 3))), 6, 6);
        if (window.LumbrosGameBus.grantMonopolyBonus) {
          window.LumbrosGameBus.grantMonopolyBonus(Math.round(saved * 10), 4, 'Weekly Grocery Coupon Mastery (' + currentStore.toUpperCase() + ')');
        }

        groceryCart = [];
        renderStoreDealsCatalog();
        updateGroceryCartUI();
        updateBankUI();
      });

      // ---- LEVEL 03: PHARMACY & HOUSEHOLD BILLS OPTIMIZER ----
      function syncLevel3SavingsUI() {
        var totalMoSaved = 0;
        if (bankState.billsOptimized.rx) totalMoSaved += 40;
        if (bankState.billsOptimized.telecom) totalMoSaved += 70;
        if (bankState.billsOptimized.electric) totalMoSaved += 55;
        if (bankState.billsOptimized.subs) totalMoSaved += 48;
        bankState.monthlyBurn = Math.max(1200, 2000 - totalMoSaved);
        var el = document.getElementById('lvl3-monthly-saved');
        if (el) el.textContent = '$' + totalMoSaved + '/MO ($' + (totalMoSaved * 12) + '/YR)';
        updateBankUI();
      }

      function wireBillBtn(btnId, key, savingsMo, costOnce, msg, dBody, dCap) {
        var btn = document.getElementById(btnId);
        if (!btn) return;
        btn.addEventListener('click', function() {
          if (bankState.billsOptimized[key]) return;
          if (costOnce > 0) {
            if (bankState.checking < costOnce) {
              var f3 = document.getElementById('level-3-feed');
              if (f3) f3.innerHTML = '<span style="color:#ff5555;">⚠️ Need $' + costOnce + ' in Checking!</span>';
              return;
            }
            bankState.checking -= costOnce;
          }
          bankState.billsOptimized[key] = true;
          btn.textContent = '✔ OPTIMIZED (SAVING $' + savingsMo + '/MO)';
          btn.style.background = 'rgba(0,255,102,0.28)';
          btn.style.borderColor = '#00ff66';
          btn.disabled = true;
          var f3ok = document.getElementById('level-3-feed');
          if (f3ok) f3ok.innerHTML = '<span style="color:#00ff66;">✔ ' + msg + '</span> Your Level 01 Financial Runway just expanded!';
          if (window.adjustSoulCalculator) window.adjustSoulCalculator(4, dBody, 5, dCap);
          syncLevel3SavingsUI();
        });
      }

      wireBillBtn('btn-fulfill-rx', 'rx', 40, 25, 'RX REFILLED WITH GENERIC COUPON (-$25 copay, saves $40/mo & +10% Body Vitality)!', 10, 5);
      wireBillBtn('btn-negotiate-utilities', 'telecom', 70, 0, 'AI TELECOM NEGOTIATOR LOCKED LOYALTY TIER (Saving $70/mo permanently)!', 3, 8);
      wireBillBtn('btn-opt-electric', 'electric', 55, 0, 'COMMUNITY SOLAR & OFF-PEAK SMART THERMOSTAT ACTIVE (Saving $55/mo)!', 4, 7);
      wireBillBtn('btn-opt-subs', 'subs', 48, 0, '3 GHOST SUBSCRIPTIONS CANCELLED (Saving $48/mo automatically)!', 2, 7);

      // ---- LEVEL 04: LIVE COMPUTED MASTER FREEDOM SCORE ----
      function updateLevel4Dashboard() {
        var c1 = (bankState.paycheckAllocated || bankState.debt < 1200);
        var c2 = (bankState.groceryTrips >= 1);
        var optCount = (bankState.billsOptimized.rx ? 1 : 0) + (bankState.billsOptimized.telecom ? 1 : 0) + (bankState.billsOptimized.electric ? 1 : 0) + (bankState.billsOptimized.subs ? 1 : 0);
        var c3 = (optCount >= 2);
        var soulScore = window.LumbrosGameBus.getSoulScore ? window.LumbrosGameBus.getSoulScore() : 85;
        var c4 = (soulScore >= 85);

        var totalScore = 40;
        if (c1) totalScore += 16;
        if (bankState.debt <= 0) totalScore += 6;
        if (c2) totalScore += 15;
        totalScore += Math.min(14, optCount * 4);
        if (c4) totalScore += 9;
        totalScore = Math.min(100, totalScore);

        function setChk(id, done, text) {
          var el = document.getElementById(id);
          if (!el) return;
          el.textContent = (done ? '✅ ' : '⬜ ') + text;
          el.style.borderColor = done ? '#00ff66' : 'rgba(255,255,255,0.15)';
          el.style.color = done ? '#00ff66' : '#8ce4a7';
        }
        setChk('chk-lvl-1', c1, 'Level 01: Allocate Paycheck or Reduce Card Debt');
        setChk('chk-lvl-2', c2, 'Level 02: Complete Weekly Deals Grocery Run (' + bankState.groceryTrips + ' done, $' + bankState.totalGrocerySaved.toFixed(2) + ' saved)');
        setChk('chk-lvl-3', c3, 'Level 03: Optimize At Least 2 Household Bills (' + optCount + '/4 done)');
        setChk('chk-lvl-4', c4, 'Soul Equilibrium ≥ 85% Coherence (Now: ' + soulScore + '%)');

        var rank = totalScore >= 90 ? 'SOVEREIGN MASTER ★' : (totalScore >= 75 ? 'HARMONIC BUILDER' : 'BUILDING MOMENTUM');
        var scoreEl = document.getElementById('master-real-world-score');
        var rankEl = document.getElementById('lvl4-rank-badge');
        if (scoreEl) scoreEl.textContent = totalScore.toFixed(1) + '% // ' + rank;
        if (rankEl) rankEl.textContent = rank;

        var b1 = document.getElementById('lvl-badge-1'); if (b1) if (c1) b1.textContent = '✔ DONE';
        var b2 = document.getElementById('lvl-badge-2'); if (b2) if (c2) b2.textContent = '✔ ' + bankState.groceryTrips + ' RUN';
        var b3 = document.getElementById('lvl-badge-3'); if (b3) if (c3) b3.textContent = '✔ ' + optCount + '/4 OPT';
        var b4 = document.getElementById('lvl-badge-4'); if (b4) b4.textContent = Math.round(totalScore) + '%';
      }

      window.LumbrosGameBus.onSoulScoreUpdate = function() { updateLevel4Dashboard(); };

      var btnClaimFreedom = document.getElementById('btn-claim-freedom-bonus');
      if (btnClaimFreedom) {
        btnClaimFreedom.addEventListener('click', function() {
          if (bankState.freedomClaimed) {
            var st = document.getElementById('lvl4-claim-status');
            if (st) st.textContent = '🏆 Sovereign Freedom Bonus already credited into Spectrum Monopoly!';
            return;
          }
          bankState.freedomClaimed = true;
          var cashBonus = 5000 + Math.round(bankState.totalGrocerySaved * 20);
          if (window.LumbrosGameBus.grantMonopolyBonus) {
            window.LumbrosGameBus.grantMonopolyBonus(cashBonus, 20, 'Real-World Life Tech Mastery Trophy');
          }
          if (window.adjustSoulCalculator) window.adjustSoulCalculator(6, 6, 8, 10);
          btnClaimFreedom.textContent = '✔ SOVEREIGN BONUS CREDITED (+$' + cashBonus.toLocaleString() + ' & +20 KARMA)';
          var st2 = document.getElementById('lvl4-claim-status');
          if (st2) {
            st2.textContent = '✨ Credited +$' + cashBonus.toLocaleString() + ' & +20% Karma into Spectrum Monopoly above! Scroll up to acquire deeds!';
            st2.style.color = '#00ff66';
          }
        });
      }

      renderStoreDealsCatalog();
      updateGroceryCartUI();
      updateBankUI();
      updateLevel4Dashboard();
    })();

    // END SPECTRUM MONOPOLY GAME ENGINE'''

pat_mono_js = r'    // =+\s*// SPECTRUM MONOPOLY GAME ENGINE // DESIGNED & DEVELOPED BY LUM[\s\S]*?// END SPECTRUM MONOPOLY GAME ENGINE'
m_mjs = re.search(pat_mono_js, home)
if not m_mjs:
    raise RuntimeError("Could not find SPECTRUM MONOPOLY GAME ENGINE JS block!")
home = home[:m_mjs.start()] + NEW_ALL_GAMES_JS + home[m_mjs.end():]
print("3. Replaced Monopoly, 2D/3D Canvas, Digital Human, Soul Calculator, Bonus Studio, and Real-World Levels JS engines.")

# ---------------------------------------------------------------------------
# 4. Strict WordPress Safety Check: ZERO raw '&&' inside any <script> block!
# ---------------------------------------------------------------------------
script_blocks = re.findall(r'<script[\s\S]*?</script>', home)
raw_amp_lines = []
for idx, sb in enumerate(script_blocks):
    for ln_i, line in enumerate(sb.split('\n'), 1):
        if '&&' in line:
            raw_amp_lines.append((idx, ln_i, line.strip()))

if raw_amp_lines:
    print(f"ERROR: Found {len(raw_amp_lines)} raw '&&' inside <script> blocks! Fixing automatically or aborting:")
    for item in raw_amp_lines:
        print(f"  Block {item[0]} Line {item[1]}: {item[2]}")
    raise RuntimeError("Raw '&&' found in script block! WordPress will mangle it.")

print("SUCCESS: Verified 0 raw '&&' inside all <script> blocks!")

with open(HOMEPAGE_PATH, 'w', encoding='utf-8') as f:
    f.write(home)

print(f"Saved upgraded homepage.html ({len(home)} chars).")
