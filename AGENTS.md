# Rules for this repository
- The authoritative master is `blender/chibi-master.blend`, licensed CC BY 4.0 as an adaptation of Chibi Base Body by monymensss. Never remodel approved anatomy or change silhouette. Record a backup and geometry/material/rig hashes before any localized edit.
- Keep Three.js viewer and existing tools. Separate third-party animation files, retargeted derivatives and database from Git and deploy builds. No copyrighted Unreal sample files in public commits.
- Test motion in actual poses, not just valid meshes. Preserve bone lengths and rest coordinates; inspect front, back and both sides. Reject or quarantine severe deformation. Explicitly document untested range and collision limitations.
