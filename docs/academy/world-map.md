# Academy world map and chapter exploration

**Direction — 7 December 2026.** The Academy should present its curriculum as an explorable world, in both the course website and desktop IDE's Academy tab. Each chapter has its own recognizable area and exercise map within a global, top-down pixel-art map. Selecting a chapter zooms into its area and reveals the lessons and exercises. At close range, the area should have a stylized isometric 3D view, with the chapter name clearly displayed alongside it. The overhead map and isometric landscape must depict the same place. This visual identity is an important product requirement, not merely decorative artwork.

The founder's first visual reference is a Minecraft Dungeons-style overhead game map: a legible arrangement of distinct regions, small landmarks, terrain, paths and markers. The second reference is an isometric landscape with block-like cliffs, forests, waterfalls, desert and mountain areas, and distinctive architecture. Use those references for spatial composition, texture, clarity and camera perspective. Create an original Klisson world, not a reproduction of existing maps, characters, icons, UI or assets. The supplied reference images are not redistributed in this repository.

## From the world to an exercise

| Level | Intended experience |
| --- | --- |
| Global map | See the learning path from above. Each chapter occupies a visually identifiable region with a readable name, progress and an obvious route to neighboring chapters. Pan, zoom, recenter or select a chapter directly. |
| Chapter selection | Selecting a region or its label focuses the camera and zooms toward the same geographic area. Reveal the chapter name, available exercises, progress and entry point to its written lesson and video. |
| Local isometric view | At close range, reveal the area's terrain, elevation and landmarks in a stylized, block-like 3D isometric view. Keep the chapter name beside the scene. The region remains recognizable from the global map. |
| Exercise map | Place core exercises, optional practice, advanced challenges and any chapter project at distinct, selectable locations. Show available and completed activities with text and shapes as well as color. |
| Working on an exercise | Open the ordinary Academy editor, course material and optional companion. Map rendering must not obstruct coding, consume resources unnecessarily or interfere with checks. |
| Return | Return to the same chapter, selected exercise and useful camera position. Zoom back to the world to choose another chapter. Preserve drafts and actual learning progress. |

**Proposal.** Start with a top-down overview and a single chapter prototype. A smooth zoom and camera transition can move from a vertical view to a fixed isometric angle; a reduced-motion or low-performance mode can switch views immediately. Use zoom thresholds with hysteresis or explicit selection to avoid flickering between views. Keep labels readable as the camera moves. Test the transition before expanding the map to the entire curriculum.

## One world, two projections

**Proposal.** Keep one versioned world layout as the source of truth for both views. The overhead map may be an authored pixel-art tile layer or a baked projection, while the close view may render lightweight voxel-style geometry. Both must be generated from, or checked against, the same region boundaries, terrain and landmark coordinates. They are not two unrelated illustrations.

| Record | Shared information |
| --- | --- |
| World | Map revision, coordinate system, bounds, terrain/elevation or asset references, chapter regions and connections. |
| Chapter region | Stable chapter ID, polygon or footprint, camera target and zoom bounds, terrain/biome, landmarks and localized title reference. |
| Exercise location | Stable exercise ID, chapter ID, position, marker type and route to the exercise. |
| Presentation | Palette, tile/sprite/mesh references, level of detail, camera transform and label anchors. |
| Learner state | Existing local Academy progress and drafts, associated with stable content IDs; map view state is separate from grading. |

Changing language or renderer must not change exercise identity or completion status. New map art and layout revisions must not invalidate course progress or deep links. Keep C and C++ paths identifiable and preserve the published prerequisites; the world layout is not a replacement for the curriculum's learning contract.

A consistency review should compare the overhead and isometric views side by side: coastlines, paths, cliffs, waterways, landmark placement, chapter boundaries and exercise anchors should correspond. Allow deliberate simplification at distant zoom levels, but do not move a landmark merely to make the close-up look better.

## Art direction and learning identity

Give each chapter a distinctive silhouette, terrain vocabulary, palette and landmark. A region can convey its subject through subtle visual metaphors rather than literal diagrams. Keep pixel edges crisp at appropriate overview scales and use clean block-like geometry, restrained textures and clear lighting at close range. Avoid clutter and over-detailed markers. The world can be playful while the exercise interface retains Klisson's professional IDE and terminal-inspired style.

Illustrative themes to explore, not approved geography or chapter names:

| Topic | Possible region motif |
| --- | --- |
| First programs | A small citrus orchard or starter village with a simple path. |
| Conditions and loops | A network of branching roads, bridges and repeating paths. |
| Functions | Workshops connected by routes, each with a distinct purpose. |
| Arrays and pointers | Organized terraces, indexed plots or linked landmarks. |
| Files | A harbor, archive or library with routes for transporting records. |
| Advanced algorithms | A mountain or fortress area with more intricate routes. |

Create an original art-direction sheet covering scale, terrain silhouettes, palette, materials, landmarks, labels and marker language. Record author, licence and source for each shipped asset. A chapter's actual title remains the reviewed French or English curriculum title; a thematic nickname is optional, not a substitute.

## Performance and access

The map must work on the same classroom devices as the Academy. Keep the first view small, load close-up assets on demand, cache replaceable assets separately from user work and suspend unnecessary rendering when the editor is active. Evaluate PixiJS for the global 2D map and Three.js for matching isometric chapter views under the [approved web stack](../technology-stack.md). These are preferred candidates, not validated production renderers. Compare first-load bytes, memory, frame responsiveness and editor impact on named school hardware before choosing a renderer. Provide a usable 2D or text/list fallback when 3D, graphics acceleration or map assets are unavailable.

Provide keyboard-operable region and exercise selection, visible focus, accessible chapter and progress labels, direct links, both themes, reduced motion and a conventional curriculum list. A teacher must be able to link directly to an exercise without requiring a camera animation. Map navigation may visualize prerequisites but must not introduce new progression locks or award completion independently of the Academy checker.

## Acceptance evidence

- Show a global top-down pixel-art map with at least two distinct chapter regions; select one and reveal its exercise locations and chapter title.
- Demonstrate a matching isometric close-up with corresponding terrain, paths and landmarks; return to the same world location without a spatial jump or lost selection.
- Open a core exercise and an optional or advanced exercise, complete a checked exercise, return to its map and verify progress is correct in both views and clients.
- Switch French/English without moving exercise identities; verify direct chapter and exercise links and restore saved progress.
- Test keyboard-only navigation, readable labels, reduced motion, narrow/projector layouts, both themes and the fallback with the 3D renderer unavailable.
- Measure asset download, memory, interaction responsiveness and the effect on editing and running code. Record results against agreed classroom budgets before expanding the world.

**Open.** Exact world geography, chapter themes, asset pipeline, projection/transition implementation, renderer and resource budgets require prototypes and founder review. Build the map in separate bricks and do not claim finished visual quality until the founder reviews the actual artwork and interaction.

[Curriculum](curriculum.md) · [Interface](../interface.md) · [Roadmap](../roadmap.md) · [Implementation checklist](../../TODO.md)
