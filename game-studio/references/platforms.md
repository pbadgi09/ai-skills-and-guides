# Platforms, versions and tools

Read this before asking about versions and tools. The facts were checked on 28 December 2026 with Xcode 27.3 and Blender 5.2; software moves, so look at the installed SDK and the current documentation before relying on a limit. Check what is on the Mac first: `xcodebuild -version`, `ls /Applications`, `xcrun simctl list runtimes`, free disk space and memory.

## Minimum version (offer these, recommended first)
| Platform | Options | Why |
|---|---|---|
| iPhone, iPad | **26 or later** (recommended), 18 or later, 27 or later | 26 and 27 run on the same iPhones (iPhone 11 and newer), so 27 reaches fewer people for no extra phones. 26 brings full-screen effects in RealityKit, instancing and Apple's on-screen touch controls. 18 adds the iPhone XR and XS, but those features need replacements. 27 adds RealityKit bloom, navigation meshes and behaviour trees. |
| Mac | **26 or later** (recommended), 15 or later, 27 or later | Same reasoning. |
| Web | **Safari 26 and current Chrome, Edge, Firefox** (recommended), or any browser with WebGL 2 | WebGPU is in current major browsers. Three.js falls back to WebGL 2, so test both paths. |

An older version than the installed simulator needs its runtime downloaded (several GB): ask first.

## Tools
Blender makes models, textures and approval renders. It cannot run a game, so it is always paired with something that can.

| Situation | Recommend | Reason |
|---|---|---|
| Apple, 2D | SpriteKit + Metal shaders | Light, native, exact pixels |
| Apple, 3D or changing views, in low poly, claymation, sci-fi fantasy | Blender + RealityKit | Their light is close to what RealityKit already does |
| Apple, 3D in pixel art or ASCII | Blender + RealityKit with a full-screen effect (26+), or a small Metal renderer | The look is one final pass |
| Apple, 3D in 90s anime, cel, comic anime, retro sci-fi, digital painting, Ghibli | Blender + own Metal renderer | These cut light *and cast shadows* into painted steps. RealityKit's surface shaders are not given the scene's lights or shadows, so its look cannot be controlled far enough |
| Web, any 3D | Blender + Three.js | Mature, free, no build step needed |
| Web, 2D | Canvas or WebGL with small own code | Smallest download |
| Apple and web together | One Three.js game, wrapped in a thin native app | One game to polish. Say the price: less native feel and speed, and App Review rejects apps that are only a wrapped website, so add haptics, game controller, offline files and saves. The alternative is two separate builds, about twice the work |

**Unreal Engine** suits large, realistic 3D worlds on Mac, iPhone and iPad. It cannot export to the web. It is a very large download, wants much more memory than 16 GB for comfort, and each release supports only certain Xcode versions: Epic's page listed Xcode 26.0 to 26.1.1 for Unreal 5.8 and did not confirm Xcode 27. Read Epic's current macOS requirements page before offering it, and tell the user plainly if it does not fit their Mac. Do not start new work in SceneKit; Apple only maintains it.

## Installing
Ask before anything is downloaded or installed, however small: engines, packages, Three.js itself, fonts, sounds, Blender add-ons, simulator runtimes. Put everything in one question with name, size, where it goes and what happens without it. Prefer what the Mac already has:
- images and measurements: `scripts/imgtool.swift`
- web preview, input and screenshots: `scripts/webrun.swift`
- local web server: `python3 -m http.server --bind 127.0.0.1`
- JavaScript without Node: `/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc -m bot.mjs` (has `print`; no `console` or `setTimeout`)

## Apple: build and test
- Swift 6, SwiftUI shell, game core as a local Swift package with no graphics imports, so bots can run it from the command line.
- Build inside the project: `xcodebuild -scheme X -destination '...' -derivedDataPath .build/dd -quiet`.
- Use simulators named `Studio <Game> iPhone` and `Studio <Game> iPad`, so cleanup can find them. `xcrun simctl create`, `boot`, `install`, `launch`, `io <id> screenshot`.
- Add launch arguments for tests: open a scene, fix the random seed, set the time of day, hide the interface.
- Do not install on the user's own iPhone or iPad without asking. Simulators do not show real speed: time frames on the Mac, estimate, and say that the phone is unmeasured until a short check is agreed.
- Support safe areas, both orientations if the game allows, iPad window sizes, keyboard and controller, Reduce Motion, VoiceOver for menus, and a pause when the app leaves the screen.

## Web: build and test
- Plain ES modules with an import map and Three.js stored in the project; no build step unless the game needs one.
- `scripts/webrun.swift URL --size 1280x720 --ready "window.game?.ready" --jsfile play.js --shot out.png`. Expose `window.game` in test mode with `state()`, `input()`, `step(n)` and `seed(n)`.
- Test at phone portrait, phone landscape, tablet and desktop sizes, touch and keyboard, tab hidden, slow start.
- Keep the first load under about 15 MB, compress textures and meshes, show something within two seconds, and start sound only after a tap.

## Speed targets
60 fps with at least 20% of the frame time free on the oldest supported device. Draw only what the camera sees, keep a small ring loaded beyond it, instance repeats, use two or three detail levels, and upscale (MetalFX on Apple) before cutting art. Test after ten minutes of play too: phones slow down when warm.
