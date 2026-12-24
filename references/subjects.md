# Translating a subject into a moving system

## Start with the cause

Describe the state that must agree across departments. Name the few independent controls a director can change. Derive the rest. If a gear drives another gear, the driver angle is a control and the follower angle is a result. If a color wave travels down a facade, the arrival time at each window is a result. If a cloth simulation drives a shadow, use the same cached cloth for both. Do not maintain parallel keyframes for relationships that can be expressed once.

Identify the evidence that will sell the shot. A wide shot can establish scale but may hide contact. A locked close-up may prove contact but conceal geography. Design coverage around the uncertainty. Decide whether precision, physical credibility, graphic rhythm or surreal transformation matters most. For a stylized film, state what may bend and which relationships must remain reliable.

## Select an appropriate representation

| Subject | Independent control | What to calculate, share or cache | Revealing test |
|---|---|---|---|
| Mechanism or product | Motor angle, piston stroke, hinge travel or assembly order | Local pivots, joint limits, contact points, gear ratio, driven links and stops. Use rigid constraints or analytical kinematics. | Lock the camera across engagement. Look for mesh overlap, gaps, sliding teeth or a disconnected shadow. |
| Animal or human | Objective, root path, contact schedule and attention | Proportioned skeleton, inverse kinematics, planted contact in support coordinates, skin, eye line, anticipation and recovery. | Watch the stance from the side and the final angle. The foot stays planted while the torso advances. |
| Fabric, fur or soft material | Pin motion, collision shape, force and stiffness | Simulate or deform with an explicit rest state. Bake once with pre-roll. Bind fine strands or wrinkles to the deformed carrier. | Scrub the reversal. The free edge should lag, then settle without passing through the carrier. |
| Fluid, smoke, impact or fracture | Emitter flux, boundary motion, impact time and velocity | Resolve scale, domain, collisions and substeps. Cache meshes, fields or rigid fragments in world time. Derive splashes, dust and transients from contacts. | Compare before, peak and aftermath. Look for lost volume, interpenetration, popping and impossible timing. |
| Architecture or static environment | Sun path, moving light, occupancy, viewpoint or sequence of construction | Real dimensions, repeatable modules, interior and exterior occlusion, shadow paths, parallax and atmosphere. | Freeze the camera. Check whether the transformation still reads. Check alignment where light crosses openings. |
| Botanical growth | Development clock, ordered parent graph, illumination or tropism | Stable attachment frames, growth fronts, branch thickness, vein and surface coordinates, wind response and age-dependent materials. | Check roots and tips under time compression. Children stay attached and appear only after their supports. |
| Crowd, swarm or particle field | Target, attractor, rhythm, obstacle or signal | Stable IDs, local neighborhood forces, delay, separation, instance variation and a cached evolving distribution. | Inspect silhouettes at reversals. Check for synchronization artifacts, teleportation and repeated clones. |
| Data, typography or abstract design | A measured variable, phase, signed distance or composition rule | Preserve identity, axis, order, units and intentional symmetries. Animate in 3D with actual geometry, materials and lights. | Sample the extreme and midpoint. Verify readable labels, truthful mappings, continuity and intended negative space. |

## A mechanical camera iris

**Premise.** A narrow shaft of light opens into a full circle, catches an imperfection, then closes. The film moves from precision to the one thing the mechanism cannot hide.

**State.** The aperture ring angle drives each blade through its pivot and guide slot. Build one blade in local space and rotate instances around the optical axis. Solve linkage against the actual slot geometry or label a kinematic approximation. Use a physical stack with clearance and correctly oriented normals. Neither a fading disc nor a changing lens f-stop creates the visible blade movement.

**Picture.** Start with a near-axial long lens and locked framing. Let a grazing strip reflection describe blade overlap. Move off-axis only where it reveals stack depth. Derive the projected light patch from the physical opening and the light source. Use a small focus change to reveal the flaw rather than moving every object.

**Timing and sound.** The ring accelerates, eases into its stop, holds, and returns. The mechanism's angular speed drives the sliding sound. A stop event controls the housing response and click. Inspect the nearly closed aperture, the maximum acceleration and the first stationary frame. If adjusting the stop time requires separately retiming the sound or blade array, correct the dependency.

## A building seen by a passing storm

**Premise.** A sunlit atrium falls dark floor by floor. One patch of reflected light remains on the ceiling after the direct sun disappears.

**State.** Keep the building static. Drive the cloud shadow and the last reflection with a shared moving occluder, sun direction, facade geometry and the reflecting surface. Define which window admits the last ray. Place any camera move on the reveal, not on the cloud animation. A locked camera may be stronger.

**Evidence.** Read the direction of travel from repeated columns. Verify that a plausible light path survives at the last bright instant. Give the room time to settle before changing exposure. Keep distant rain and interior acoustics tied to the room and openings, with no invented impact required.

## A drop hitting woven cloth

**Premise.** A bead balances on a thread, falls onto a taut weave and is absorbed. The last visible change is a dark patch spreading out along the fibers.

**State.** Define a thread-scale reference, surface tension and wetting behavior. Choose a simulated drop or an explicitly art-directed volume-preserving surface. Derive a contact time and position from that surface. Send the same result to the fabric deflection, wetness field, microdroplets and close-mic transient. Let wetness spread preferentially along the weave. Encode elapsed physical time independently of slow-motion playback.

**Evidence.** Hold the camera on the contact area. Inspect the last separated frame and first merged frame for a floating shadow or a pop. Verify the light reflection stays attached and the liquid does not remain duplicated as both a full bead and a soaked patch. Use simulation for effects whose credibility depends on dynamics. A designed approximation needs to be identified honestly.

## Decide what survives from Squirrel View

Keep dependency order, one performance, manipulation of time, precise local detail, selective computation, optical consistency, synchronized outputs and short diagnostic renders. Keep individual helper functions only if they fit. Replace the animal rig, particular story, original framing, scene-specific atmosphere and every hardcoded timing assumption when they no longer serve the new film. A shot can be fully faithful to the method while sharing no visible motif with the original.
