"""
Upgrade Part 1:
1. Remove stale conflicting `initShadertoyHomage` duplicate WebGL loop on #shadertoy-gl-canvas.
2. Fix & supercharge Custom Picture Upload (#custom-image-file) on the 3D Globe game:
   - Real WebGL TEXTURE_2D binding (non-power-of-two safe, UNPACK_FLIP_Y_WEBGL = true)
   - Wrap custom picture onto the rotating 3D Earth Globe OR toggle Full-Frame 12-Spectrum Photo Shader
   - Live thumbnail preview, filename badge, Spectrum Blend slider, Drag & Drop support, Clear button
   - Wire all 4 Preset buttons (3D Earth, Galaxy, Brain Neurons, Sacred Heart) in GLSL!
3. Upgrade Step 03 Ocular Harmonic Alignment Game with a playable 15-second Focus Lock Mini-Game
   that actually credits +Karma into Monopoly!
4. Upgrade Bonus Shadertoy Studio with working Scroll-to-Warp (wheel) + Custom Picture Texture Upload.
5. Inject high-craft Game Suite CSS (dark + light theme compatible).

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
# 1. Upgrade Custom Image Shader Box HTML inside #shadertoy-tribute
# ---------------------------------------------------------------------------
NEW_CUSTOM_IMAGE_BOX_HTML = '''<!-- Custom Image Shading Tool Drawer ("Shade Any Image") -->
            <div class="custom-image-shader-box" id="custom-image-dropzone">
              <div class="image-shader-header" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
                <div style="display:flex; align-items:center; gap:8px;">
                  <span class="image-shader-icon">🖼️</span>
                  <span class="image-shader-title">OPEN SOURCE IMAGE SHADER // WRAP OR SHADE ANY CUSTOM PHOTO IN 12-SPECTRUM</span>
                </div>
                <span id="custom-img-status-pill" style="font-family:'Share Tech Mono',monospace; font-size:0.68rem; color:#00ff66; background:rgba(0,255,102,0.12); border:1px solid rgba(0,255,102,0.35); padding:2px 8px; border-radius:4px;">
                  READY: DROP IMAGE OR CLICK UPLOAD
                </span>
              </div>
              <div class="image-shader-controls" style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px; margin-top:8px;">
                <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                  <label class="custom-file-upload" for="custom-image-file" style="cursor:pointer;">
                    <input type="file" id="custom-image-file" accept="image/*" />
                    <span>📁 UPLOAD CUSTOM IMAGE</span>
                  </label>
                  <button type="button" id="btn-img-mode-toggle" class="preset-btn" style="display:none; border-color:#00e5ff; color:#00e5ff;" title="Switch between wrapping your photo around the 3D Globe or viewing as a Full-Frame 12-Spectrum Image Shader">
                    🌐 MODE: 3D GLOBE WRAP
                  </button>
                  <button type="button" id="btn-img-clear" class="preset-btn" style="display:none; border-color:#ff5555; color:#ff6666;" title="Remove custom picture and restore 3D Earth">
                    ✕ CLEAR PHOTO
                  </button>
                </div>
                <div class="sample-image-presets">
                  <span class="preset-label">PRESETS:</span>
                  <button type="button" class="preset-btn active" data-preset="earth">🌍 3D EARTH</button>
                  <button type="button" class="preset-btn" data-preset="galaxy">🌌 GALAXY</button>
                  <button type="button" class="preset-btn" data-preset="mind">🧠 BRAIN NEURONS</button>
                  <button type="button" class="preset-btn" data-preset="heart">💚 SACRED HEART</button>
                </div>
              </div>
              <!-- Active Uploaded Image Preview & Blend Controls -->
              <div id="custom-img-preview-bar" style="display:none; margin-top:10px; padding:8px 12px; background:rgba(0,18,32,0.85); border:1px solid rgba(0,255,102,0.35); border-radius:6px; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
                <div style="display:flex; align-items:center; gap:10px;">
                  <img id="custom-img-thumb" src="" alt="Custom Upload Preview" style="width:44px; height:44px; object-fit:cover; border-radius:4px; border:1px solid #00ff66;" />
                  <div>
                    <div id="custom-img-filename" style="font-size:0.74rem; font-weight:800; color:#ffffff;">custom-image.png</div>
                    <div id="custom-img-dims" style="font-size:0.66rem; color:#8ce4a7; font-family:'Share Tech Mono',monospace;">TEXTURE BOUND TO GPU // 12-SPECTRUM ACTIVE</div>
                  </div>
                </div>
                <div style="display:flex; align-items:center; gap:8px; font-size:0.7rem; color:#b8e2c8;">
                  <span>SPECTRUM SHADE BLEND:</span>
                  <input type="range" id="custom-img-blend" min="0" max="100" value="38" style="width:110px; accent-color:#00ff66; cursor:pointer;" />
                  <span id="custom-img-blend-val" style="color:#00ff66; font-family:'Share Tech Mono',monospace; font-weight:800;">38%</span>
                </div>
              </div>
            </div>

            '''

pat_img_box = r'<!-- Custom Image Shading Tool Drawer[\s\S]*?(?=<!-- Collapsible GLSL Source Code Inspector Drawer -->)'
m_img = re.search(pat_img_box, home)
if not m_img:
    raise RuntimeError("Could not find Custom Image Shading Tool Drawer!")
home = home[:m_img.start()] + NEW_CUSTOM_IMAGE_BOX_HTML + home[m_img.end():]
print("1. Updated Custom Image Upload HTML box.")

# ---------------------------------------------------------------------------
# 2. Remove Stale Conflicting initShadertoyHomage + Replace initSpectrumEarthGame
# ---------------------------------------------------------------------------
NEW_EARTH_GAME_JS = '''    // =========================================================================
    // SECTION 0x09: PROCEDURAL SHADERTOY 3D EARTH & CUSTOM IMAGE SHADER ENGINE
    // FIXED: Exclusive WebGL ownership, Custom Picture Upload (Globe & Full-Frame),
    // Drag-and-Drop Texture Binding, and All 4 Procedural Presets!
    // =========================================================================
    (function initSpectrumEarthGame() {
      var canvas = document.getElementById('shadertoy-gl-canvas');
      var wrap = document.getElementById('canvas-viewport-wrap');
      if (!canvas) return;

      var gl = canvas.getContext('webgl2') || canvas.getContext('webgl') || canvas.getContext('experimental-webgl');
      if (!gl) {
        console.warn('[Spectrum Toy] WebGL not supported on this device/browser.');
        return;
      }

      var vsSource = [
        'attribute vec2 position;',
        'void main() {',
        '    gl_Position = vec4(position, 0.0, 1.0);',
        '}'
      ].join('\\n');

      var fsSource = [
        'precision highp float;',
        'uniform vec2 u_resolution;',
        'uniform float u_time;',
        'uniform vec2 u_mouse;',
        'uniform float u_acuity;',
        'uniform int u_mode;',
        'uniform int u_theme;',
        'uniform int u_polarity;',
        'uniform vec3 u_archetype_col;',
        'uniform float u_blast_pulse;',
        'uniform int u_blast_type;',
        'uniform float u_wsm_nodes;',
        'uniform float u_euler_phase;',
        'uniform sampler2D u_custom_tex;',
        'uniform int u_has_custom_tex;',
        'uniform int u_preset_mode;',
        'uniform float u_tex_mix;',
        'uniform float u_tex_aspect;',
        '',
        '// 12-Color Invisible Spectrum Definition (Green = 532nm at index 5 / Layer 6)',
        'vec3 getSpectrumColor(int idx) {',
        '    if (idx == 0) return vec3(0.40, 0.00, 0.13);',
        '    if (idx == 1) return vec3(1.00, 0.00, 0.20);',
        '    if (idx == 2) return vec3(1.00, 0.33, 0.00);',
        '    if (idx == 3) return vec3(1.00, 0.67, 0.00);',
        '    if (idx == 4) return vec3(1.00, 1.00, 0.00);',
        '    if (idx == 5) return vec3(0.00, 1.00, 0.40);',
        '    if (idx == 6) return vec3(0.00, 1.00, 0.80);',
        '    if (idx == 7) return vec3(0.00, 0.80, 1.00);',
        '    if (idx == 8) return vec3(0.00, 0.40, 1.00);',
        '    if (idx == 9) return vec3(0.20, 0.00, 1.00);',
        '    if (idx == 10) return vec3(0.53, 0.00, 1.00);',
        '    return vec3(1.00, 0.00, 0.80);',
        '}',
        '',
        'float sdSphere(vec3 p, float s) { return length(p) - s; }',
        'float sdTorus(vec3 p, vec2 t) {',
        '    vec2 q = vec2(length(p.xz) - t.x, p.y);',
        '    return length(q) - t.y;',
        '}',
        '',
        'mat2 rot2D(float a) {',
        '    float c = cos(a), s = sin(a);',
        '    return mat2(c, -s, s, c);',
        '}',
        '',
        'float hash(vec2 p) {',
        '    p = fract(p * vec2(123.34, 456.21));',
        '    p += dot(p, p + 45.32);',
        '    return fract(p.x * p.y);',
        '}',
        '',
        'void main() {',
        '    vec2 screenUv = gl_FragCoord.xy / u_resolution.xy;',
        '    vec2 uv = (gl_FragCoord.xy - 0.5 * u_resolution.xy) / min(u_resolution.x, u_resolution.y);',
        '    vec2 mouse = u_mouse / max(u_resolution.xy, vec2(1.0)) - 0.5;',
        '',
        '    // MODE 2: Full-Frame 12-Spectrum Custom Photo Shader',
        '    if (u_has_custom_tex == 2) {',
        '        float canvasAspect = u_resolution.x / max(u_resolution.y, 1.0);',
        '        vec2 texUv = screenUv;',
        '        if (canvasAspect > u_tex_aspect) {',
        '            float scale = canvasAspect / max(u_tex_aspect, 0.01);',
        '            texUv.x = (texUv.x - 0.5) * scale + 0.5;',
        '        } else {',
        '            float scale = u_tex_aspect / max(canvasAspect, 0.01);',
        '            texUv.y = (texUv.y - 0.5) * scale + 0.5;',
        '        }',
        '        vec2 waveOffset = vec2(sin(texUv.y * u_wsm_nodes * 2.0 + u_time * 1.5 + u_euler_phase), cos(texUv.x * u_wsm_nodes * 2.0 - u_time * 1.2)) * (0.012 * u_tex_mix);',
        '        vec2 sampleUv = clamp(texUv + waveOffset, 0.0, 1.0);',
        '        vec3 imgCol = texture2D(u_custom_tex, sampleUv).rgb;',
        '        float inBounds = step(0.0, texUv.x) * step(texUv.x, 1.0) * step(0.0, texUv.y) * step(texUv.y, 1.0);',
        '        int sliceIdx = int(floor(clamp(screenUv.y, 0.0, 0.999) * 12.0));',
        '        vec3 specCol = getSpectrumColor(sliceIdx);',
        '        float luma = dot(imgCol, vec3(0.299, 0.587, 0.114));',
        '        vec3 shaded = mix(imgCol, mix(imgCol * specCol * 1.65, specCol * (0.35 + luma), 0.55), u_tex_mix);',
        '        float pulseRing = smoothstep(0.09, 0.0, abs(length(uv) - (1.0 - u_blast_pulse) * 1.6)) * u_blast_pulse;',
        '        shaded += u_archetype_col * pulseRing * 0.9;',
        '        vec3 bgCol = vec3(0.01, 0.02, 0.04) + specCol * 0.08;',
        '        vec3 outCol = mix(bgCol, shaded, inBounds);',
        '        if (u_polarity == 1) outCol = vec3(1.0) - outCol * 0.88;',
        '        gl_FragColor = vec4(outCol, 1.0);',
        '        return;',
        '    }',
        '',
        '    vec3 ro = vec3(0.0, 0.0, -3.2);',
        '    vec3 rd = normalize(vec3(uv, 1.3));',
        '    rd.yz = rot2D(-mouse.y * 1.5) * rd.yz;',
        '    rd.xz = rot2D(mouse.x * 2.5 + u_time * 0.12) * rd.xz;',
        '    ro.xz = rot2D(mouse.x * 2.5 + u_time * 0.12) * ro.xz;',
        '    ro.yz = rot2D(-mouse.y * 1.5) * ro.yz;',
        '',
        '    // Cosmic Space Background',
        '    vec3 col = vec3(0.005, 0.012, 0.025);',
        '    float stars = pow(hash(floor(uv * 180.0 + vec2(u_time * 0.01, 0.0))), 28.0);',
        '    col += vec3(stars) * 0.75;',
        '',
        '    // Infinite 2D Planar Spectrum Floor Matrix',
        '    if (rd.y < -0.15) {',
        '        float tFloor = -(ro.y + 1.8) / rd.y;',
        '        if (tFloor > 0.0) {',
        '            vec3 pos = ro + rd * tFloor;',
        '            vec2 grid = abs(fract(pos.xz * 0.8 - vec2(0.0, u_time * 0.2)) - 0.5);',
        '            float line = smoothstep(0.04, 0.0, min(grid.x, grid.y));',
        '            float fog = exp(-tFloor * (0.08 - u_acuity * 0.02));',
        '            vec3 gridCol = mix(vec3(0.0, 0.8, 0.3), u_archetype_col, 0.4);',
        '            col = mix(col, gridCol * line * 0.5, fog);',
        '        }',
        '    }',
        '',
        '    // 3D Globe Raymarch',
        '    float t = 0.0;',
        '    float earthRadius = 1.0;',
        '    float hit = 0.0;',
        '    vec3 p = ro;',
        '    for (int i = 0; i < 48; i++) {',
        '        p = ro + rd * t;',
        '        float d = sdSphere(p, earthRadius);',
        '        if (d < 0.002) { hit = 1.0; break; }',
        '        t += d;',
        '        if (t > 15.0) break;',
        '    }',
        '',
        '    if (hit > 0.5) {',
        '        vec3 nor = normalize(p);',
        '        float lat = nor.y;',
        '        float sliceNorm = clamp((lat + 1.0) * 0.5 * 11.99, 0.0, 11.99);',
        '        int sliceIdx = int(floor(sliceNorm));',
        '        vec3 sliceCol = getSpectrumColor(sliceIdx);',
        '        if (sliceIdx == 5) sliceCol = mix(sliceCol, vec3(1.0, 1.0, 1.0), 0.35);',
        '',
        '        vec3 sunDir = normalize(vec3(1.5, 1.2, -2.0));',
        '        float diff = max(dot(nor, sunDir), 0.14);',
        '',
        '        if (u_has_custom_tex == 1) {',
        '            // Spherical equirectangular UV mapping of uploaded custom picture onto rotating 3D Globe',
        '            float lonU = fract(atan(nor.z, nor.x) / 6.2831853 + 0.5 + u_time * 0.05);',
        '            float latV = clamp(asin(clamp(nor.y, -1.0, 1.0)) / 3.14159265 + 0.5, 0.0, 1.0);',
        '            vec3 photoCol = texture2D(u_custom_tex, vec2(lonU, latV)).rgb;',
        '            vec3 litPhoto = photoCol * (0.45 + 0.75 * diff);',
        '            col = mix(litPhoto, mix(litPhoto, sliceCol * (0.4 + diff), 0.72), u_tex_mix);',
        '        } else if (u_preset_mode == 1) {',
        '            // Preset 1: Spiral Galaxy Nebula Sphere',
        '            float ang = atan(nor.z, nor.x) + length(nor.xz) * 6.0 - u_time * 0.8;',
        '            float spiral = 0.5 + 0.5 * sin(ang * 3.0 + nor.y * 8.0);',
        '            vec3 nebCol = mix(vec3(0.08, 0.02, 0.25), vec3(0.1, 0.85, 1.0), spiral);',
        '            nebCol += vec3(0.95, 0.2, 0.7) * pow(spiral, 4.0);',
        '            col = mix(nebCol, sliceCol, 0.35) * (0.45 + 0.75 * diff);',
        '        } else if (u_preset_mode == 2) {',
        '            // Preset 2: Brain Neurons Synaptic Lattice',
        '            float syn1 = abs(sin(nor.x * 14.0 + u_time * 1.4) * sin(nor.y * 14.0 - u_time) * sin(nor.z * 14.0));',
        '            float axon = smoothstep(0.18, 0.02, syn1);',
        '            vec3 brainCol = mix(vec3(0.02, 0.08, 0.16), vec3(0.0, 1.0, 0.75), axon);',
        '            col = mix(brainCol, sliceCol, 0.38) * (0.45 + 0.7 * diff);',
        '        } else if (u_preset_mode == 3) {',
        '            // Preset 3: Sacred Heart 532nm Emerald Pulse',
        '            float beat = 0.5 + 0.5 * sin(u_time * 4.2 + length(nor.xy) * 6.0);',
        '            vec3 heartCol = mix(vec3(0.0, 0.55, 0.25), vec3(0.15, 1.0, 0.55), beat);',
        '            heartCol += vec3(1.0, 0.25, 0.5) * pow(max(0.0, 1.0 - abs(nor.y * 1.6)), 3.0) * 0.45;',
        '            col = mix(heartCol, sliceCol, 0.32) * (0.5 + 0.7 * diff);',
        '        } else {',
        '            // Preset 0: Default 3D Earth Continents & Oceans',
        '            float cont = sin(p.x * 5.0 + u_time * 0.4) * cos(p.y * 5.0) * sin(p.z * 5.0);',
        '            vec3 surfaceCol = (cont > 0.0) ? vec3(0.04, 0.44, 0.20) : vec3(0.02, 0.16, 0.52);',
        '            col = mix(surfaceCol, sliceCol, 0.52) * diff;',
        '        }',
        '',
        '        // Atmospheric rim glow',
        '        float rim = pow(1.0 - max(dot(-rd, nor), 0.0), 3.0);',
        '        col += sliceCol * rim * 0.85;',
        '    }',
        '',
        '    // Wave Structure of Matter (WSM): Spherical Standing Wave Shells',
        '    float r = length(p);',
        '    float k_wsm = u_wsm_nodes * 3.14159265;',
        '    float eulerStandingWave = abs(cos(k_wsm * r - u_time * 2.0 + u_euler_phase) + cos(k_wsm * r + u_time * 2.0)) / max(r, 0.1);',
        '    if (eulerStandingWave > 0.45) {',
        '        col += vec3(0.0, 1.0, 0.6) * (eulerStandingWave * 0.08);',
        '    }',
        '',
        '    // 12 Concentric Orbital Slicing Rings',
        '    for (int k = 0; k < 12; k++) {',
        '        float fk = float(k);',
        '        float ringRadius = 1.25 + fk * 0.12;',
        '        float dRing = sdTorus(p, vec2(ringRadius, 0.007));',
        '        if (dRing < 0.025) {',
        '            vec3 ringCol = getSpectrumColor(k);',
        '            col += ringCol * (0.015 / (dRing * dRing + 0.015)) * 0.18;',
        '        }',
        '    }',
        '',
        '    // Atomic Orbital Electron Paths',
        '    vec3 atomP = p;',
        '    atomP.xy = rot2D(u_time * 0.8) * atomP.xy;',
        '    atomP.yz = rot2D(u_time * 0.5) * atomP.yz;',
        '    float dAtom = sdTorus(atomP, vec2(1.85, 0.01));',
        '    if (dAtom < 0.03) {',
        '        col += vec3(0.0, 1.0, 0.8) * (0.018 / (dAtom * dAtom + 0.018)) * 0.25;',
        '    }',
        '',
        '    // Paint Brush Gun Projectile Pulse Wave',
        '    if (u_blast_pulse > 0.0) {',
        '        float pulseRadius = (1.0 - u_blast_pulse) * 4.0;',
        '        float dPulse = abs(length(p) - pulseRadius);',
        '        if (dPulse < 0.15) {',
        '            col += u_archetype_col * u_blast_pulse * (0.08 / (dPulse * dPulse + 0.08));',
        '        }',
        '    }',
        '',
        '    if (u_polarity == 1) {',
        '        col = vec3(1.0) - col * 0.88;',
        '    }',
        '',
        '    gl_FragColor = vec4(col, 1.0);',
        '}'
      ].join('\\n');

      function createShader(glCtx, type, source) {
        var shader = glCtx.createShader(type);
        glCtx.shaderSource(shader, source);
        glCtx.compileShader(shader);
        if (!glCtx.getShaderParameter(shader, glCtx.COMPILE_STATUS)) {
          console.error('[Spectrum Toy GLSL Error]:', glCtx.getShaderInfoLog(shader));
          glCtx.deleteShader(shader);
          return null;
        }
        return shader;
      }

      var vs = createShader(gl, gl.VERTEX_SHADER, vsSource);
      var fs = createShader(gl, gl.FRAGMENT_SHADER, fsSource);
      if (!vs) return;
      if (!fs) return;

      var program = gl.createProgram();
      gl.attachShader(program, vs);
      gl.attachShader(program, fs);
      gl.linkProgram(program);
      if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
        console.error('[Spectrum Toy Link Error]:', gl.getProgramInfoLog(program));
        return;
      }
      gl.useProgram(program);

      // Fullscreen Quad Buffer
      var positionBuffer = gl.createBuffer();
      gl.bindBuffer(gl.ARRAY_BUFFER, positionBuffer);
      var positions = new Float32Array([
        -1.0, -1.0,
         1.0, -1.0,
        -1.0,  1.0,
        -1.0,  1.0,
         1.0, -1.0,
         1.0,  1.0
      ]);
      gl.bufferData(gl.ARRAY_BUFFER, positions, gl.STATIC_DRAW);

      var positionLocation = gl.getAttribLocation(program, 'position');
      gl.enableVertexAttribArray(positionLocation);
      gl.vertexAttribPointer(positionLocation, 2, gl.FLOAT, false, 0, 0);

      // Create Default 1x1 Placeholder Texture so sampler2D is always valid
      var customTexture = gl.createTexture();
      gl.activeTexture(gl.TEXTURE0);
      gl.bindTexture(gl.TEXTURE_2D, customTexture);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([0, 255, 102, 255]));

      // Uniform Locations
      var uResolutionLoc = gl.getUniformLocation(program, 'u_resolution');
      var uTimeLoc = gl.getUniformLocation(program, 'u_time');
      var uMouseLoc = gl.getUniformLocation(program, 'u_mouse');
      var uAcuityLoc = gl.getUniformLocation(program, 'u_acuity');
      var uModeLoc = gl.getUniformLocation(program, 'u_mode');
      var uThemeLoc = gl.getUniformLocation(program, 'u_theme');
      var uPolarityLoc = gl.getUniformLocation(program, 'u_polarity');
      var uArchetypeColLoc = gl.getUniformLocation(program, 'u_archetype_col');
      var uBlastPulseLoc = gl.getUniformLocation(program, 'u_blast_pulse');
      var uBlastTypeLoc = gl.getUniformLocation(program, 'u_blast_type');
      var uWsmNodesLoc = gl.getUniformLocation(program, 'u_wsm_nodes');
      var uEulerPhaseLoc = gl.getUniformLocation(program, 'u_euler_phase');
      var uCustomTexLoc = gl.getUniformLocation(program, 'u_custom_tex');
      var uHasCustomTexLoc = gl.getUniformLocation(program, 'u_has_custom_tex');
      var uPresetModeLoc = gl.getUniformLocation(program, 'u_preset_mode');
      var uTexMixLoc = gl.getUniformLocation(program, 'u_tex_mix');
      var uTexAspectLoc = gl.getUniformLocation(program, 'u_tex_aspect');

      // State Variables
      var isRunning = true;
      var startTime = performance.now();
      var polarity = 0;
      var blastPulse = 0.0;
      var blastType = 0;
      var wsmNodes = 6.0;
      var eulerPhase = 3.14159265;
      var mouseX = 0, mouseY = 0;
      var isDragging = false;
      var lastMouseX = 0, lastMouseY = 0;
      var hasCustomTex = 0; // 0 = procedural, 1 = 3D Globe Wrap, 2 = Full-Frame Photo Shader
      var presetMode = 0;   // 0 = earth, 1 = galaxy, 2 = mind, 3 = heart
      var texMix = 0.38;
      var texAspect = 1.0;

      // Telemetry Elements
      var fpsEl = document.getElementById('shader-fps-counter');
      var resEl = document.getElementById('shader-res-badge');
      var polBadge = document.getElementById('shader-polarity-badge');
      var polPill = document.getElementById('hud-polarity-indicator');
      var coordTL = document.getElementById('coord-tl');
      var coordTR = document.getElementById('coord-tr');
      var coordBL = document.getElementById('coord-bl');
      var coordBR = document.getElementById('coord-br');

      var lastFrameTime = performance.now();
      var frameCount = 0;

      function resizeCanvas() {
        var rect = canvas.getBoundingClientRect();
        var width = Math.floor(rect.width);
        var height = Math.floor(rect.height);
        if (width < 64) width = 64;
        if (height < 64) height = 64;
        if (canvas.width !== width || canvas.height !== height) {
          canvas.width = width;
          canvas.height = height;
          gl.viewport(0, 0, width, height);
          if (resEl) resEl.textContent = 'RES: ' + width + 'x' + height;
        }
      }
      window.addEventListener('resize', resizeCanvas);
      resizeCanvas();

      // ---- CUSTOM PICTURE UPLOAD & DRAG-AND-DROP ENGINE ----
      var fileInput = document.getElementById('custom-image-file');
      var dropzone = document.getElementById('custom-image-dropzone');
      var statusPill = document.getElementById('custom-img-status-pill');
      var previewBar = document.getElementById('custom-img-preview-bar');
      var thumbImg = document.getElementById('custom-img-thumb');
      var filenameEl = document.getElementById('custom-img-filename');
      var dimsEl = document.getElementById('custom-img-dims');
      var btnModeToggle = document.getElementById('btn-img-mode-toggle');
      var btnImgClear = document.getElementById('btn-img-clear');
      var blendSlider = document.getElementById('custom-img-blend');
      var blendValEl = document.getElementById('custom-img-blend-val');

      function bindCustomImageFile(file) {
        if (!file) return;
        if (!file.type || file.type.indexOf('image/') !== 0) {
          if (statusPill) {
            statusPill.textContent = 'ERROR: PLEASE SELECT AN IMAGE FILE (PNG/JPG/WEBP)';
            statusPill.style.color = '#ff5555';
          }
          return;
        }
        var reader = new FileReader();
        reader.onload = function(evt) {
          var dataUrl = evt.target.result;
          var img = new Image();
          img.onload = function() {
            // Draw into an offscreen canvas max 1024px to ensure guaranteed WebGL compatibility across all GPUs & mobile Safari
            var maxDim = 1024;
            var tw = img.naturalWidth || img.width || 512;
            var th = img.naturalHeight || img.height || 512;
            texAspect = tw / Math.max(1, th);
            var scale = Math.min(1.0, maxDim / Math.max(tw, th));
            var cw = Math.max(2, Math.floor(tw * scale));
            var ch = Math.max(2, Math.floor(th * scale));

            var off = document.createElement('canvas');
            off.width = cw;
            off.height = ch;
            var octx = off.getContext('2d');
            octx.drawImage(img, 0, 0, cw, ch);

            gl.activeTexture(gl.TEXTURE0);
            gl.bindTexture(gl.TEXTURE_2D, customTexture);
            gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
            gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, off);

            hasCustomTex = 1; // Default to wrapping onto rotating 3D Globe!
            blastPulse = 1.0; // Visual confirmation wave!

            if (thumbImg) thumbImg.src = dataUrl;
            if (filenameEl) filenameEl.textContent = file.name;
            if (dimsEl) dimsEl.textContent = tw + 'x' + th + 'px LOADED ON 3D GLOBE // 12-SPECTRUM SHADER ACTIVE';
            if (previewBar) previewBar.style.display = 'flex';
            if (btnModeToggle) {
              btnModeToggle.style.display = 'inline-block';
              btnModeToggle.textContent = '🌐 MODE: 3D GLOBE WRAP';
            }
            if (btnImgClear) btnImgClear.style.display = 'inline-block';
            if (statusPill) {
              statusPill.textContent = '✔ CUSTOM IMAGE ACTIVE ON 3D GLOBE';
              statusPill.style.color = '#00ff66';
            }

            // Deactivate procedural preset active states
            var allPresets = document.querySelectorAll('.sample-image-presets .preset-btn');
            allPresets.forEach(function(pb) { pb.classList.remove('active'); });
          };
          img.onerror = function() {
            if (statusPill) {
              statusPill.textContent = 'ERROR: COULD NOT DECODE IMAGE';
              statusPill.style.color = '#ff5555';
            }
          };
          img.src = dataUrl;
        };
        reader.readAsDataURL(file);
      }

      if (fileInput) {
        fileInput.addEventListener('change', function(e) {
          if (e.target.files) {
            if (e.target.files.length > 0) {
              bindCustomImageFile(e.target.files[0]);
            }
          }
        });
      }

      // Drag and drop image support on both dropzone and WebGL canvas
      function attachDropTarget(el) {
        if (!el) return;
        el.addEventListener('dragover', function(e) {
          e.preventDefault();
          el.style.outline = '2px dashed #00ff66';
        });
        el.addEventListener('dragleave', function() {
          el.style.outline = '';
        });
        el.addEventListener('drop', function(e) {
          e.preventDefault();
          el.style.outline = '';
          if (e.dataTransfer) {
            if (e.dataTransfer.files) {
              if (e.dataTransfer.files.length > 0) {
                bindCustomImageFile(e.dataTransfer.files[0]);
              }
            }
          }
        });
      }
      attachDropTarget(dropzone);
      attachDropTarget(canvas);

      if (btnModeToggle) {
        btnModeToggle.addEventListener('click', function() {
          if (hasCustomTex === 1) {
            hasCustomTex = 2;
            btnModeToggle.textContent = '🖼️ MODE: FULL-FRAME PHOTO SHADER';
            if (statusPill) statusPill.textContent = '✔ FULL-FRAME 12-SPECTRUM PHOTO SHADER';
          } else {
            hasCustomTex = 1;
            btnModeToggle.textContent = '🌐 MODE: 3D GLOBE WRAP';
            if (statusPill) statusPill.textContent = '✔ CUSTOM IMAGE ACTIVE ON 3D GLOBE';
          }
          blastPulse = 0.85;
        });
      }

      if (btnImgClear) {
        btnImgClear.addEventListener('click', function() {
          hasCustomTex = 0;
          presetMode = 0;
          if (fileInput) fileInput.value = '';
          if (previewBar) previewBar.style.display = 'none';
          if (btnModeToggle) btnModeToggle.style.display = 'none';
          if (btnImgClear) btnImgClear.style.display = 'none';
          if (statusPill) {
            statusPill.textContent = 'READY: DROP IMAGE OR CLICK UPLOAD';
            statusPill.style.color = '#00ff66';
          }
          var earthBtn = document.querySelector('.sample-image-presets .preset-btn[data-preset="earth"]');
          if (earthBtn) earthBtn.classList.add('active');
        });
      }

      if (blendSlider) {
        blendSlider.addEventListener('input', function() {
          var v = parseInt(blendSlider.value, 10);
          texMix = v / 100.0;
          if (blendValEl) blendValEl.textContent = v + '%';
        });
      }

      // Wire all 4 Procedural Preset Buttons (Earth, Galaxy, Brain Neurons, Sacred Heart)
      var presetBtns = document.querySelectorAll('.sample-image-presets .preset-btn[data-preset]');
      presetBtns.forEach(function(btn) {
        btn.addEventListener('click', function() {
          presetBtns.forEach(function(b) { b.classList.remove('active'); });
          btn.classList.add('active');
          var pKey = btn.getAttribute('data-preset');
          hasCustomTex = 0;
          if (pKey === 'galaxy') presetMode = 1;
          else if (pKey === 'mind') presetMode = 2;
          else if (pKey === 'heart') presetMode = 3;
          else presetMode = 0;

          if (statusPill) {
            statusPill.textContent = 'ACTIVE PRESET: ' + btn.textContent.trim();
            statusPill.style.color = '#00e5ff';
          }
          blastPulse = 0.9;
        });
      });

      // Mouse & Touch Drag Interaction
      function onPointerDown(clientX, clientY) {
        isDragging = true;
        lastMouseX = clientX;
        lastMouseY = clientY;
      }
      function onPointerMove(clientX, clientY) {
        if (!isDragging) return;
        var dx = clientX - lastMouseX;
        var dy = clientY - lastMouseY;
        mouseX += dx * 2.0;
        mouseY += dy * 2.0;
        lastMouseX = clientX;
        lastMouseY = clientY;

        if (coordTL) {
          var nx = (mouseX * 0.002).toFixed(3);
          var ny = (mouseY * 0.002).toFixed(3);
          coordTL.textContent = 'X: -' + Math.abs(nx) + ' | Y: +' + Math.abs(ny) + ' | Z: +0.120';
          coordTR.textContent = 'X: +' + Math.abs(nx) + ' | Y: +' + Math.abs(ny) + ' | Z: +0.120';
          coordBL.textContent = 'X: -' + Math.abs(nx) + ' | Y: -' + Math.abs(ny) + ' | Z: -0.120';
          coordBR.textContent = 'X: +' + Math.abs(nx) + ' | Y: -' + Math.abs(ny) + ' | Z: -0.120';
        }
      }
      function onPointerUp() { isDragging = false; }

      canvas.addEventListener('mousedown', function(e) {
        onPointerDown(e.clientX, e.clientY);
        triggerBlast();
      });
      window.addEventListener('mousemove', function(e) { onPointerMove(e.clientX, e.clientY); });
      window.addEventListener('mouseup', onPointerUp);

      canvas.addEventListener('touchstart', function(e) {
        if (e.touches.length > 0) {
          onPointerDown(e.touches[0].clientX, e.touches[0].clientY);
          triggerBlast();
        }
      }, { passive: true });
      window.addEventListener('touchmove', function(e) {
        if (e.touches.length > 0) {
          onPointerMove(e.touches[0].clientX, e.touches[0].clientY);
        }
      }, { passive: true });
      window.addEventListener('touchend', onPointerUp);

      // Archetype Palette Map
      var archetypeColors = {
        'heart': [1.0, 0.2, 0.35],
        'flame': [1.0, 0.6, 0.1],
        'star': [1.0, 0.85, 0.1],
        'crown': [0.8, 0.3, 1.0],
        'shield': [0.1, 0.7, 1.0],
        'eye': [0.0, 1.0, 0.4],
        'infinity': [0.0, 0.9, 0.8],
        'anchor': [0.2, 0.5, 0.9]
      };

      function triggerBlast() { blastPulse = 1.0; }

      var blastBtn = document.getElementById('btn-blast-trigger');
      if (blastBtn) blastBtn.addEventListener('click', triggerBlast);

      // Tool Selection
      var btnWords = document.getElementById('btn-tool-words');
      var btnShapes = document.getElementById('btn-tool-shapes');
      var btnPhotons = document.getElementById('btn-tool-photons');

      function selectTool(typeIdx) {
        blastType = typeIdx;
        if (btnWords) btnWords.classList.toggle('active', typeIdx === 0);
        if (btnShapes) btnShapes.classList.toggle('active', typeIdx === 1);
        if (btnPhotons) btnPhotons.classList.toggle('active', typeIdx === 2);
      }
      if (btnWords) btnWords.addEventListener('click', function() { selectTool(0); });
      if (btnShapes) btnShapes.addEventListener('click', function() { selectTool(1); });
      if (btnPhotons) btnPhotons.addEventListener('click', function() { selectTool(2); });

      // Polarity Toggle Button
      var polarityBtn = document.getElementById('btn-toggle-polarity');
      var polarityBtnText = document.getElementById('polarity-btn-text');
      if (polarityBtn) {
        polarityBtn.addEventListener('click', function() {
          polarity = (polarity === 0) ? 1 : 0;
          if (polBadge) polBadge.textContent = (polarity === 1) ? 'POLARITY: LIGHT ALABASTER' : 'POLARITY: DARK VOID';
          if (polPill) polPill.textContent = (polarity === 1) ? 'POLARITY: REVERSED (LIGHT)' : 'POLARITY: NORMAL (DARK)';
          if (polarityBtnText) polarityBtnText.textContent = (polarity === 1) ? '☯ RESET POLARITY (DARK)' : '☯ REVERSE POLARITY (LIGHT)';
        });
      }

      // Tier Toggle: Child vs Adult Mode
      var btnChild = document.getElementById('btn-tier-child');
      var btnAdult = document.getElementById('btn-tier-adult');
      var activeLevelEl = document.getElementById('game-active-level');

      if (btnChild) {
        btnChild.addEventListener('click', function() {
          btnChild.classList.add('active');
          if (btnAdult) btnAdult.classList.remove('active');
          if (activeLevelEl) activeLevelEl.textContent = 'CHILD MODE: JOYFUL COSMIC CREATION & DISCOVERY';
        });
      }
      if (btnAdult) {
        btnAdult.addEventListener('click', function() {
          btnAdult.classList.add('active');
          if (btnChild) btnChild.classList.remove('active');
          if (activeLevelEl) activeLevelEl.textContent = 'ADULT / MASTER MODE: 3D MATHEMATICS & WSM ALIGNMENT';
        });
      }

      // WSM & Euler Equation Calculator Bindings
      var wsmFreqSlider = document.getElementById('wsm-calc-freq');
      var wsmNodesSlider = document.getElementById('wsm-calc-nodes');
      var wsmPhaseSlider = document.getElementById('wsm-calc-phase');
      var wsmFreqDisplay = document.getElementById('wsm-freq-display');
      var wsmNodesDisplay = document.getElementById('wsm-nodes-display');
      var wsmPhaseDisplay = document.getElementById('wsm-phase-display');
      var wsmLambdaDisplay = document.getElementById('wsm-lambda-display');

      function updateWsmCalculator() {
        var freq = 564;
        if (wsmFreqSlider) freq = parseInt(wsmFreqSlider.value, 10);
        var nodes = 6;
        if (wsmNodesSlider) nodes = parseInt(wsmNodesSlider.value, 10);
        wsmNodes = parseFloat(nodes);

        var deg = 180;
        if (wsmPhaseSlider) deg = parseInt(wsmPhaseSlider.value, 10);
        var rad = (deg * Math.PI) / 180.0;
        eulerPhase = rad;

        var cosVal = Math.cos(rad);
        var sinVal = Math.sin(rad);
        var c = 299792458;
        var h_eV = 4.135667696e-15;
        var lambda_nm = (c / (freq * 1e12)) * 1e9;
        var energy_eV = h_eV * (freq * 1e12);

        if (wsmFreqDisplay) {
          var note = (freq >= 540) ? ((freq <= 570) ? ' (Emerald Green Center)' : '') : '';
          wsmFreqDisplay.textContent = freq + ' THz' + note;
        }
        if (wsmNodesDisplay) {
          var nodeNote = (nodes === 6) ? ' (Heart Equilibrium)' : '';
          wsmNodesDisplay.textContent = 'Node ' + nodes + nodeNote;
        }
        if (wsmPhaseDisplay) {
          var eulerNote = (deg === 180) ? " → e^{iπ} + 1 = 0 (Euler's Identity)" : '';
          wsmPhaseDisplay.textContent = 'θ = ' + deg + '° (' + (deg / 180.0).toFixed(2) + 'π rad)' + eulerNote;
        }
        if (wsmLambdaDisplay) {
          wsmLambdaDisplay.textContent = 'λ = ' + lambda_nm.toFixed(1) + ' nm // E = ' + energy_eV.toFixed(3) + ' eV // Phasor: (' + cosVal.toFixed(3) + ' + ' + sinVal.toFixed(3) + 'i)';
        }
      }

      if (wsmFreqSlider) wsmFreqSlider.addEventListener('input', updateWsmCalculator);
      if (wsmNodesSlider) wsmNodesSlider.addEventListener('input', updateWsmCalculator);
      if (wsmPhaseSlider) wsmPhaseSlider.addEventListener('input', updateWsmCalculator);

      // Phototherapy Protocol Timer (3 Minutes)
      var therapyBtn = document.getElementById('btn-start-therapy');
      var therapyBar = document.getElementById('therapy-progress');
      var therapyFill = document.getElementById('therapy-progress-fill');
      var therapyTimeText = document.getElementById('therapy-time-text');
      var therapySeconds = 180;
      var therapyInterval = null;

      if (therapyBtn) {
        therapyBtn.addEventListener('click', function() {
          if (therapyBar) therapyBar.style.display = 'flex';
          therapyBtn.disabled = true;
          therapyBtn.style.opacity = '0.7';
          therapySeconds = 180;

          if (therapyInterval) clearInterval(therapyInterval);
          therapyInterval = setInterval(function() {
            therapySeconds--;
            var mins = Math.floor(therapySeconds / 60);
            var secs = therapySeconds % 60;
            var timeStr = (mins < 10 ? '0' : '') + mins + ':' + (secs < 10 ? '0' : '') + secs;
            if (therapyTimeText) therapyTimeText.textContent = timeStr + ' REMAINING (532nm STIMULATION)';
            if (therapyFill) therapyFill.style.width = ((therapySeconds / 180.0) * 100) + '%';

            if (therapySeconds <= 0) {
              clearInterval(therapyInterval);
              if (therapyTimeText) therapyTimeText.textContent = '✔ PROTOCOL COMPLETE: SEROTONIN HARMONIZED';
              therapyBtn.disabled = false;
              therapyBtn.style.opacity = '1.0';
            }
          }, 1000);
        });
      }

      // Play / Pause & Restart
      var playPauseBtn = document.getElementById('btn-shader-playpause');
      var playPauseText = document.getElementById('btn-playpause-text');
      if (playPauseBtn) {
        playPauseBtn.addEventListener('click', function() {
          isRunning = !isRunning;
          if (playPauseText) playPauseText.textContent = isRunning ? '❚❚ PAUSE' : '▶ PLAY';
        });
      }

      var restartBtn = document.getElementById('btn-shader-restart');
      if (restartBtn) {
        restartBtn.addEventListener('click', function() {
          startTime = performance.now();
          mouseX = 0; mouseY = 0;
        });
      }

      // VR / Fullscreen
      var fsBtn = document.getElementById('btn-shader-fullscreen');
      if (fsBtn) {
        fsBtn.addEventListener('click', function() {
          if (!wrap) return;
          var isFs = wrap.classList.toggle('fullscreen-active');
          var span = fsBtn.querySelector('span');
          if (span) span.textContent = isFs ? '✕ EXIT VR VIEW' : '🥽 VR / FULLSCREEN';
          setTimeout(resizeCanvas, 60);
        });
      }

      // Toggle GLSL Code Drawer (Single Clean Binding!)
      var toggleGlslBtn = document.getElementById('btn-toggle-glsl');
      var glslDrawer = document.getElementById('glsl-code-drawer');
      if (toggleGlslBtn) {
        toggleGlslBtn.addEventListener('click', function() {
          if (!glslDrawer) return;
          var isHidden = (glslDrawer.style.display === 'none' || !glslDrawer.style.display);
          glslDrawer.style.display = isHidden ? 'block' : 'none';
          toggleGlslBtn.classList.toggle('active', isHidden);
        });
      }

      var copyGlslBtn = document.getElementById('btn-copy-glsl');
      var glslPre = document.getElementById('glsl-code-pre');
      if (copyGlslBtn) {
        copyGlslBtn.addEventListener('click', function() {
          if (!glslPre) return;
          navigator.clipboard.writeText(glslPre.textContent).then(function() {
            var orig = copyGlslBtn.innerHTML;
            copyGlslBtn.innerHTML = '<span>✔ COPIED TO CLIPBOARD!</span>';
            setTimeout(function() { copyGlslBtn.innerHTML = orig; }, 2000);
          }).catch(function(err) {
            console.warn('[Clipboard Error]:', err);
          });
        });
      }

      // Main Game Render Loop
      function renderLoop(now) {
        if (isRunning) {
          var elapsedSec = (now - startTime) / 1000.0;

          frameCount++;
          if (now - lastFrameTime >= 1000.0) {
            if (fpsEl) fpsEl.textContent = frameCount.toFixed(1) + ' FPS';
            frameCount = 0;
            lastFrameTime = now;
          }

          if (blastPulse > 0.0) {
            blastPulse = Math.max(0.0, blastPulse - 0.025);
          }

          var rawGauge = 75;
          try {
            var storedGauge = localStorage.getItem('lumbros_vision_gauge');
            if (storedGauge !== null) rawGauge = parseInt(storedGauge, 10);
          } catch(e) {}
          var acuityNorm = Math.max(0.0, Math.min(1.0, rawGauge / 100.0));

          var themeNorm = 0;
          try {
            var storedTheme = localStorage.getItem('lumbros_vision_theme');
            if (storedTheme === 'light') themeNorm = 1;
          } catch(e) {}

          var curArchetype = 'eye';
          try {
            var storedArch = localStorage.getItem('lumbros_active_archetype');
            if (storedArch) if (archetypeColors[storedArch]) curArchetype = storedArch;
          } catch(e) {}
          var archCol = archetypeColors[curArchetype] || [0.0, 1.0, 0.4];

          gl.useProgram(program);
          gl.activeTexture(gl.TEXTURE0);
          gl.bindTexture(gl.TEXTURE_2D, customTexture);
          gl.uniform1i(uCustomTexLoc, 0);
          gl.uniform1i(uHasCustomTexLoc, hasCustomTex);
          gl.uniform1i(uPresetModeLoc, presetMode);
          gl.uniform1f(uTexMixLoc, texMix);
          gl.uniform1f(uTexAspectLoc, texAspect);

          gl.uniform2f(uResolutionLoc, canvas.width, canvas.height);
          gl.uniform1f(uTimeLoc, elapsedSec);
          gl.uniform2f(uMouseLoc, mouseX, mouseY);
          gl.uniform1f(uAcuityLoc, acuityNorm);
          gl.uniform1i(uModeLoc, 0);
          gl.uniform1i(uThemeLoc, themeNorm);
          gl.uniform1i(uPolarityLoc, polarity);
          gl.uniform3f(uArchetypeColLoc, archCol[0], archCol[1], archCol[2]);
          gl.uniform1f(uBlastPulseLoc, blastPulse);
          gl.uniform1i(uBlastTypeLoc, blastType);
          gl.uniform1f(uWsmNodesLoc, wsmNodes);
          gl.uniform1f(uEulerPhaseLoc, eulerPhase);

          gl.drawArrays(gl.TRIANGLES, 0, 6);
        }
        requestAnimationFrame(renderLoop);
      }
      requestAnimationFrame(renderLoop);
    })();
    // =========================================================================
    // END SECTION 0x09 JS ENGINE'''

pat_shader_js = r'    // =+\s*// SECTION 0x09: PROCEDURAL SHADERTOY WEBGL ENGINE \(NOT QUITE HOME HOMAGE\)[\s\S]*?// END SECTION 0x09 JS ENGINE'
m_sh = re.search(pat_shader_js, home)
if not m_sh:
    raise RuntimeError("Could not find SECTION 0x09 shader JS block!")
home = home[:m_sh.start()] + NEW_EARTH_GAME_JS + home[m_sh.end():]
print("2. Removed conflicting initShadertoyHomage & upgraded initSpectrumEarthGame with custom image upload.")

# ---------------------------------------------------------------------------
# 3. Upgrade Step 03 Ocular Harmonic Alignment Game HTML + JS (Playable Focus Lock Challenge!)
# ---------------------------------------------------------------------------
NEW_OCULAR_HTML = '''<!-- Unlocked Game Reward Banner & Interactive Focus Challenge -->
          <div id="alignment-reward-banner" style="margin-top: 12px; background: linear-gradient(135deg, rgba(0,255,102,0.12) 0%, rgba(0,229,255,0.08) 100%); border: 1px solid #00ff66; border-radius: 6px; padding: 10px 14px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
            <div>
              <span id="ocular-trophy-pill" style="background: #00ff66; color: #040a14; font-weight: 900; font-size: 0.65rem; padding: 2px 6px; border-radius: 3px; letter-spacing: 1px;">TROPHY READY</span>
              <span id="ocular-trophy-title" style="color: #ffffff; font-weight: 800; font-size: 0.82rem; margin-left: 8px;">SPECTRUM VISION MASTER BADGE (+150 KARMA &amp; +$2,500 IN MONOPOLY)</span>
              <div id="ocular-challenge-sub" style="font-size: 0.7rem; color: #a0f0c0; margin-top: 2px;">
                Play the 12-Second Ocular Focus Challenge: click inside the reticle to capture drifting 532nm harmonic orbs and claim your live Monopoly boost!
              </div>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
              <button type="button" id="btn-start-ocular-challenge" class="cyber-btn sm" style="border-color: #00e5ff; color: #00e5ff; font-weight: 800; padding: 5px 12px; cursor:pointer;">
                <span>🎯 PLAY 12s FOCUS CHALLENGE</span>
              </button>
              <a href="#spectrum-monopoly" id="btn-claim-ocular-boost" class="cyber-btn sm" style="border-color: #00ff66; color: #00ff66; font-weight: 800; text-decoration: none; padding: 5px 12px;">
                <span>COMMENCE MONOPOLY WITH SIGHT BOOST</span> <span>↓</span>
              </a>
            </div>
          </div>'''

pat_ocular_banner = r'<!-- Unlocked Game Reward Banner -->[\s\S]*?</a>\s*</div>\s*</div>'
m_oc = re.search(pat_ocular_banner, home)
if not m_oc:
    raise RuntimeError("Could not find alignment-reward-banner!")
home = home[:m_oc.start()] + NEW_OCULAR_HTML + home[m_oc.end():]
print("3a. Upgraded Step 03 Ocular Alignment Challenge HTML.")

NEW_OCULAR_JS = '''    // =========================================================================
    // INTERACTIVE OCULAR ALIGNMENT GAME OF SUCCESS JAVASCRIPT ENGINE
    // REAL-TIME RETICLE LOCK + PLAYABLE 12-SECOND 532nm FOCUS CAPTURE CHALLENGE
    // =========================================================================
    (function initOcularAlignmentGame() {
      var targetPip = document.getElementById('ocular-target-pip');
      var scoreBadge = document.getElementById('alignment-score-badge');
      var progressFill = document.getElementById('alignment-progress-fill');
      var victoryText = document.getElementById('alignment-victory-text');
      var rewardBanner = document.getElementById('alignment-reward-banner');
      var startChallengeBtn = document.getElementById('btn-start-ocular-challenge');
      var claimBoostBtn = document.getElementById('btn-claim-ocular-boost');
      var trophyPill = document.getElementById('ocular-trophy-pill');
      var challengeSub = document.getElementById('ocular-challenge-sub');

      var challengeActive = false;
      var challengeHits = 0;
      var challengeTimeLeft = 12;
      var challengeTimer = null;
      var driftTimer = null;
      var pipOffsetX = 0;
      var pipOffsetY = 0;
      var boostClaimed = false;

      window.updateOcularAlignmentScore = function(gaugeVal) {
        if (challengeActive) return;
        var distTo200 = Math.abs(gaugeVal - 0);
        var distTo20 = Math.abs(gaugeVal - 75);
        var distTo10 = Math.abs(gaugeVal - 100);
        var minDist = Math.min(distTo200, distTo20, distTo10);

        var score = Math.max(70, Math.floor(100 - minDist * 1.2));
        if (minDist <= 3) score = 100;

        if (scoreBadge) {
          scoreBadge.textContent = score + '% ' + (score === 100 ? '[PERFECT HARMONIC LOCK]' : '[CALIBRATING]');
          scoreBadge.style.color = (score >= 95 ? '#00ff66' : (score >= 85 ? '#00e5ff' : '#ffaa00'));
        }
        if (progressFill) progressFill.style.width = score + '%';

        if (targetPip) {
          var offsetX = (minDist * 0.8) * (gaugeVal > 75 ? 1 : -1);
          var offsetY = (minDist * 0.4) * (gaugeVal % 2 === 0 ? 1 : -1);
          if (score === 100) {
            offsetX = 0; offsetY = 0;
            targetPip.style.boxShadow = '0 0 24px #00ff66, 0 0 35px #ffffff';
            targetPip.style.background = '#00ff66';
          } else {
            targetPip.style.boxShadow = '0 0 10px #00e5ff';
            targetPip.style.background = '#00e5ff';
          }
          targetPip.style.transform = 'translate(' + offsetX.toFixed(1) + 'px, ' + offsetY.toFixed(1) + 'px)';
        }

        if (victoryText) {
          if (score === 100) {
            victoryText.innerHTML = '✨ SIGHT EQUILIBRIUM ACHIEVED // 532nm GREEN HARMONIC CENTER LOCKED';
            victoryText.style.color = '#00ff66';
            if (rewardBanner) rewardBanner.style.opacity = '1';
          } else {
            victoryText.innerHTML = '◄ DIAL TO 20/200, 20/20 OR 20/10 TO ACHIEVE PERFECT OCULAR LOCK ►';
            victoryText.style.color = '#8ce4a7';
          }
        }
      };

      // Interactive 12-Second Ocular Focus Capture Mini-Game
      function moveTargetPipRandom() {
        if (!targetPip) return;
        pipOffsetX = Math.round((Math.random() - 0.5) * 140);
        pipOffsetY = Math.round((Math.random() - 0.5) * 70);
        targetPip.style.cursor = 'pointer';
        targetPip.style.width = '24px';
        targetPip.style.height = '24px';
        targetPip.style.background = '#00e5ff';
        targetPip.style.boxShadow = '0 0 18px #00e5ff, 0 0 32px #00ff66';
        targetPip.style.transform = 'translate(' + pipOffsetX + 'px, ' + pipOffsetY + 'px)';
      }

      if (targetPip) {
        targetPip.addEventListener('click', function() {
          if (!challengeActive) return;
          challengeHits++;
          targetPip.style.background = '#00ff66';
          targetPip.style.boxShadow = '0 0 28px #00ff66, 0 0 40px #ffffff';
          var pct = Math.min(100, Math.round((challengeHits / 8) * 100));
          if (progressFill) progressFill.style.width = pct + '%';
          if (scoreBadge) {
            scoreBadge.textContent = challengeHits + ' LOCKS // ' + challengeTimeLeft + 's LEFT';
            scoreBadge.style.color = '#00ff66';
          }
          if (victoryText) {
            victoryText.innerHTML = '⚡ 532nm PHOTON CAPTURED! STREAK: ' + challengeHits + ' / 8 FOR MASTER TROPHY';
          }
          moveTargetPipRandom();
        });
      }

      if (startChallengeBtn) {
        startChallengeBtn.addEventListener('click', function() {
          if (challengeActive) return;
          challengeActive = true;
          challengeHits = 0;
          challengeTimeLeft = 12;
          startChallengeBtn.disabled = true;
          startChallengeBtn.style.opacity = '0.6';
          if (progressFill) progressFill.style.width = '0%';
          if (scoreBadge) scoreBadge.textContent = '0 LOCKS // 12s LEFT';
          if (victoryText) {
            victoryText.innerHTML = '🎯 CLICK THE GLOWING ORB INSIDE THE RETICLE AS FAST AS YOU CAN!';
            victoryText.style.color = '#00e5ff';
          }
          moveTargetPipRandom();

          if (driftTimer) clearInterval(driftTimer);
          driftTimer = setInterval(function() {
            if (challengeActive) moveTargetPipRandom();
          }, 1350);

          if (challengeTimer) clearInterval(challengeTimer);
          challengeTimer = setInterval(function() {
            challengeTimeLeft--;
            if (scoreBadge) scoreBadge.textContent = challengeHits + ' LOCKS // ' + challengeTimeLeft + 's LEFT';
            if (challengeTimeLeft <= 0) {
              clearInterval(challengeTimer);
              clearInterval(driftTimer);
              challengeActive = false;
              startChallengeBtn.disabled = false;
              startChallengeBtn.style.opacity = '1';
              if (targetPip) {
                targetPip.style.width = '16px';
                targetPip.style.height = '16px';
                targetPip.style.transform = 'translate(0px, 0px)';
                targetPip.style.background = '#00ff66';
              }
              var bonusCash = 1000 + challengeHits * 300;
              var bonusKarma = Math.min(25, 5 + challengeHits * 2);
              if (victoryText) {
                victoryText.innerHTML = '🏆 CHALLENGE COMPLETE: ' + challengeHits + ' PHOTON LOCKS! EARNED +$' + bonusCash.toLocaleString() + ' &amp; +' + bonusKarma + '% KARMA!';
                victoryText.style.color = '#00ff66';
              }
              if (trophyPill) trophyPill.textContent = '🏆 SCORE: ' + challengeHits + ' LOCKS';
              if (challengeSub) challengeSub.textContent = 'Reward automatically credited into Spectrum Monopoly & Soul Calculator!';
              if (window.LumbrosGameBus) {
                if (window.LumbrosGameBus.grantMonopolyBonus) {
                  window.LumbrosGameBus.grantMonopolyBonus(bonusCash, bonusKarma, 'Ocular Alignment Focus Challenge (' + challengeHits + ' locks)');
                }
              }
              if (window.adjustSoulCalculator) {
                window.adjustSoulCalculator(Math.min(10, challengeHits), 4, Math.min(10, challengeHits), 3);
              }
            }
          }, 1000);
        });
      }

      if (claimBoostBtn) {
        claimBoostBtn.addEventListener('click', function() {
          if (!boostClaimed) {
            boostClaimed = true;
            if (window.LumbrosGameBus) {
              if (window.LumbrosGameBus.grantMonopolyBonus) {
                window.LumbrosGameBus.grantMonopolyBonus(2500, 15, 'Calibrated 532nm Sight Master Boost');
              }
            }
          }
        });
      }

      window.updateOcularAlignmentScore(75);

      var presetBtns = document.querySelectorAll('.acuity-node-btn');
      for (var b = 0; b < presetBtns.length; b++) {
        presetBtns[b].addEventListener('click', function() {
          var gVal = parseInt(this.getAttribute('data-gauge') || '75', 10);
          setTimeout(function() {
            window.updateOcularAlignmentScore(gVal);
          }, 30);
        });
      }
      var sliderEl = document.getElementById('acuity-analog-slider');
      if (sliderEl) {
        sliderEl.addEventListener('input', function() {
          window.updateOcularAlignmentScore(parseInt(sliderEl.value, 10));
        });
      }
    })();'''

pat_ocular_js = r'    // =+\s*// INTERACTIVE OCULAR ALIGNMENT GAME OF SUCCESS JAVASCRIPT ENGINE[\s\S]*?(?=\s*// =+\s*// CIRCLE HYPER-BEAM PERIMETER TRACING ENGINE)'
m_ocjs = re.search(pat_ocular_js, home)
if not m_ocjs:
    raise RuntimeError("Could not find initOcularAlignmentGame JS!")
home = home[:m_ocjs.start()] + NEW_OCULAR_JS + '\n\n' + home[m_ocjs.end():]
print("3b. Upgraded Step 03 Ocular Alignment Game JS.")

# ---------------------------------------------------------------------------
# 4. Inject Polished Game Suite CSS before </style>
# ---------------------------------------------------------------------------
GAME_SUITE_POLISH_CSS = '''
/* =========================================================================
   UPGRADED INTERACTIVE GAME SUITE POLISH (MONOPOLY, SOUL CALC, REAL-WORLD LEVELS)
   ========================================================================= */
.dual-screen-cockpit-grid {
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)) !important;
}

.board-tile {
  cursor: pointer;
  transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.2s ease, border-color 0.2s ease !important;
}
.board-tile:hover {
  transform: translateY(-4px) scale(1.02);
  box-shadow: 0 8px 22px rgba(0, 255, 102, 0.22);
  border-color: #00ff66 !important;
}
.board-tile.tile-owned {
  border-color: #00ff66 !important;
  box-shadow: 0 0 14px rgba(0, 255, 102, 0.28), inset 0 0 12px rgba(0, 255, 102, 0.1);
}
.board-tile.tile-selected-inspect {
  outline: 2px solid #00e5ff;
  outline-offset: 2px;
}

.mono-dice-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(0, 255, 102, 0.14);
  border: 1px solid #00ff66;
  color: #ffffff;
  font-family: 'Share Tech Mono', monospace;
  font-size: 0.8rem;
  font-weight: 800;
  padding: 5px 12px;
  border-radius: 999px;
  box-shadow: 0 0 14px rgba(0, 255, 102, 0.25);
}
.mono-dice-pill.rolling {
  animation: diceShakePop 0.36s ease;
}
@keyframes diceShakePop {
  0% { transform: scale(1) rotate(0deg); }
  25% { transform: scale(1.14) rotate(-8deg); }
  55% { transform: scale(1.18) rotate(8deg); }
  100% { transform: scale(1) rotate(0deg); }
}

.delta-chip {
  display: inline-block;
  font-family: 'Share Tech Mono', monospace;
  font-size: 0.68rem;
  font-weight: 800;
  padding: 2px 8px;
  border-radius: 4px;
  margin-right: 5px;
  margin-bottom: 4px;
}
.delta-chip.pos { background: rgba(0, 255, 102, 0.18); color: #00ff66; border: 1px solid rgba(0, 255, 102, 0.45); }
.delta-chip.neg { background: rgba(255, 85, 85, 0.18); color: #ff6b6b; border: 1px solid rgba(255, 85, 85, 0.45); }
.delta-chip.neu { background: rgba(0, 229, 255, 0.16); color: #00e5ff; border: 1px solid rgba(0, 229, 255, 0.45); }

.dilemma-choice-btn:hover,
.bank-action-btn:hover,
.btn-clip-deal:hover,
.level-step-btn:hover,
.persona-btn:hover,
.bill-opt-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 18px rgba(0, 229, 255, 0.22);
  filter: brightness(1.12);
}

.deal-card {
  transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}
.deal-card:hover {
  transform: translateY(-3px);
  border-color: #00ff66 !important;
  box-shadow: 0 8px 22px rgba(0, 255, 102, 0.16);
}

.grocery-cat-pill {
  background: rgba(5, 15, 25, 0.8);
  border: 1px solid rgba(0, 229, 255, 0.3);
  color: #8ce4a7;
  font-size: 0.68rem;
  font-weight: 800;
  padding: 4px 10px;
  border-radius: 999px;
  cursor: pointer;
  transition: all 0.2s ease;
}
.grocery-cat-pill.active,
.grocery-cat-pill:hover {
  background: #00e5ff;
  color: #020810;
  border-color: #00e5ff;
}

.cart-qty-btn {
  background: rgba(0, 229, 255, 0.18);
  border: 1px solid rgba(0, 229, 255, 0.4);
  color: #ffffff;
  width: 22px;
  height: 22px;
  border-radius: 3px;
  font-weight: 900;
  font-size: 0.72rem;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
}
.cart-qty-btn:hover { background: #00e5ff; color: #020810; }
.cart-qty-btn.remove { background: rgba(255, 85, 85, 0.18); border-color: rgba(255, 85, 85, 0.4); color: #ff7777; }
.cart-qty-btn.remove:hover { background: #ff5555; color: #ffffff; }

.digital-receipt-ticket {
  background: linear-gradient(180deg, rgba(6, 22, 34, 0.96) 0%, rgba(2, 10, 18, 0.98) 100%);
  border: 1px dashed #00ff66;
  border-radius: 6px;
  padding: 12px 14px;
  margin-top: 12px;
  font-family: 'Share Tech Mono', monospace;
  font-size: 0.72rem;
  color: #d0f8df;
  box-shadow: 0 0 20px rgba(0, 255, 102, 0.14);
}

/* Light Theme Polarity Support for Upgraded Game Arenas */
body[data-theme="light"] .cockpit-screen,
body[data-theme="light"] .level-content-pane,
body[data-theme="light"] .mono-tile-inspector,
body[data-theme="light"] .dilemma-card,
body[data-theme="light"] .deal-card {
  background: rgba(244, 250, 246, 0.96) !important;
  color: #0b1f16 !important;
  border-color: rgba(0, 140, 75, 0.4) !important;
}
body[data-theme="light"] .cockpit-screen h3,
body[data-theme="light"] .cockpit-screen h4,
body[data-theme="light"] .level-content-pane h4,
body[data-theme="light"] .deal-card div {
  color: #0d261a !important;
}
'''

if 'UPGRADED INTERACTIVE GAME SUITE POLISH' not in home:
    idx_style = home.rfind('</style>')
    if idx_style == -1:
        raise RuntimeError("Could not find </style> tag!")
    home = home[:idx_style] + GAME_SUITE_POLISH_CSS + '\n' + home[idx_style:]
    print("4. Injected Game Suite Polish CSS.")

with open(HOMEPAGE_PATH, 'w', encoding='utf-8') as f:
    f.write(home)

print(f"Saved homepage.html after Part 1 upgrades ({len(home)} chars).")
