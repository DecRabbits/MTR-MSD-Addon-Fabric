# MTR-MSD-Addon-Fabric — Technical Notes

## Port Target

Port MTR-MSD-Addon from 1.19.2 to 1.20.1, re-based on YMTR (non-official MTR community fork).

## Key Finding: Full YMTR API Compatibility

Every `import mtr.*` type used by MSD exists in YMTR under the same package path. **Zero Java source modification required.**

| MSD `import mtr.*` | YMTR Location | Compatible |
|---|---|---|
| `mtr.RegistryObject` | `common/.../RegistryObject.java` | ✅ |
| `mtr.Registry` | `common/.../Registry.java` | ✅ |
| `mtr.CreativeModeTabs` + `Wrapper` | `common/.../CreativeModeTabs.java` | ✅ |
| `mtr.mappings.RegistryUtilities` | `fabric/.../FabricRegistryUtilities.java` | ✅ |
| `mtr.mappings.BlockEntityMapper` | | ✅ |
| `mtr.mappings.EntityBlockMapper` | | ✅ |
| `mtr.mappings.NetworkUtilities` | | ✅ |
| `mtr.mappings.BlockMapper` | | ✅ |
| `mtr.mappings.Utilities` | | ✅ |
| `mtr.block.IBlock` | | ✅ |

## Build Configuration Fixes

Only `build.gradle` / `fabric/build.gradle` / `settings.gradle` changes were needed:

1. `implementation files(...)` → `modImplementation files(...)` (for Loom remap)
2. Remove `@jar` suffix from Fabric API dependency
3. Comment out Forge module (YMTR does not support Forge)

No Java source code was touched.

## Reference

- NeoMTR ProMax (lx branch) has fully integrated MSD, uses a custom `MSDRegistry` + `@ExpectPlatform` layer — not required for this project.
- YMTR 3.5.6 provides the standard `mtr.Registry` + `mtr.RegistryUtilities` API used directly by MSD.