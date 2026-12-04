# libil2cpp.so + global-metadata.dat — full inspection

Read-only analysis. The two inputs were never executed, modified or uploaded.

## 1. Identification

| | libil2cpp.so | global-metadata.dat |
|---|---|---|
| size | 184,044,016 B | 56,970,552 B |
| sha256 | `bf70daa86a1c0224b6e0191918a7912829615858f31eb2c4fd644d020effbdff` | `b5c17097aff9a98563d16a6ad6fe81f09879264b1bc5c4643f40f8d7d129422f` |
| format | ELF64 little-endian, `ET_DYN`, AArch64 (e_machine 0xB7), stripped | Unity IL2CPP metadata, magic `0xfab11baf`, layout v31 |
| role | Unity IL2CPP runtime, arm64-v8a, hardened | managed metadata (names, types, literals) |

Product: **Garena Free Fire** (`com.dts.freefireth`, domains `freefiremobile.com`, `garena.sg`, `garenanow.com`), development channel: build path `D:/BuildOutput_PRELive_astc/FFVersion/br_latest/...`, internal namespaces `COW`, `COW.GamePlay`, `COW.Gameplay.UGC`.

## 2. Metadata layout (v31, 0x100-byte header)

| section                              | offset   | size     | end        |
|--------------------------------------|----------|----------|------------|
| sanity                               | 0        | 4        | 0xfab11baf |
| version                              | 4        | 4        | 31         |
| stringLiteral                        | 256      | 408072   | 408328     |
| stringLiteralData                    | 408328   | 1594036  | 2002364    |
| string                               | 2002364  | 16048368 | 18050732   |
| events                               | 18050732 | 5016     | 18055748   |
| properties                           | 18055748 | 518380   | 18574128   |
| methods                              | 18574128 | 13453160 | 32027288   |
| parameterDefaultValues               | 32027288 | 155088   | 32182376   |
| fieldDefaultValues                   | 32182376 | 2707392  | 34889768   |
| fieldAndParameterDefaultValueData    | 34889772 | 3458612  | 38348384   |
| fieldMarshaledSizes                  | 38348384 | 278412   | 38626796   |
| parameters                           | 38626796 | 3342492  | 41969288   |
| fields                               | 41969288 | 5707692  | 47676980   |
| genericParameters                    | 47676980 | 32256    | 47709236   |
| genericParameterConstraints          | 47709236 | 2704     | 47711940   |
| genericContainers                    | 47711940 | 27104    | 47739044   |
| nestedTypes                          | 47739044 | 48124    | 47787168   |
| interfaces                           | 47787168 | 34296    | 47821464   |
| vtableMethods                        | 47821464 | 3038948  | 50860412   |
| interfaceOffsets                     | 50860412 | 311432   | 51171844   |
| typeDefinitions                      | 51171844 | 3839176  | 55011020   |
| images                               | 55011020 | 2240     | 55013260   |
| assemblies                           | 55013260 | 3584     | 55016844   |
| fieldRefs                            | 55016844 | 8536     | 55025380   |
| referencedAssemblies                 | 55025380 | 1256     | 55026636   |
| attributeData                        | 55026636 | 1198164  | 56224800   |
| attributeDataRange                   | 56224800 | 679176   | 56903976   |
| unresolvedVirtualCallParameterTypes  | 56903976 | 35372    | 56939348   |
| unresolvedVirtualCallParameterRanges | 56939348 | 22432    | 56961780   |
| windowsRuntimeTypeNames              | 56961780 | 0        | 56961780   |
| windowsRuntimeStrings                | 56961780 | 0        | 56961780   |
| exportedTypeDefinitions              | 56961780 | 8772     | 56970552   |

Every section is contiguous, each size is an exact multiple of its record size, and the last section ends at byte 56,970,552 — exactly EOF. Nothing is truncated or encrypted.

| metric | value |
|---|---|
| assemblies / images | 56 |
| type definitions | 43,627 |
| methods | 336,329 |
| fields | 475,641 |
| properties / events | 25,919 / 209 |
| string literals | 51,009 |
| strings in heap | 578,575 |
| distinct namespaces | 298 |

## 3. Assemblies

| assembly                                         | asm_token  | types | methods | fields |
|--------------------------------------------------|------------|-------|---------|--------|
| Assembly-CSharp.dll                              | 0x20000001 | 37343 | 289423  | 448490 |
| mscorlib.dll                                     | 0x20000001 | 1637  | 12570   | 7028   |
| UnityEngine.UIElementsModule.dll                 | 0x20000001 | 1093  | 7477    | 4239   |
| Assembly-CSharp-firstpass.dll                    | 0x20000001 | 633   | 5262    | 3948   |
| UnityEngine.CoreModule.dll                       | 0x20000001 | 775   | 4752    | 2624   |
| zxing.unity.dll                                  | 0x20000001 | 370   | 2577    | 1789   |
| protobuf-net.dll                                 | 0x20000001 | 141   | 1467    | 576    |
| System.dll                                       | 0x20000001 | 255   | 1728    | 1358   |
| UnityEngine.UI.dll                               | 0x20000001 | 205   | 1900    | 862    |
| UnityEngine.TextCoreTextEngineModule.dll         | 0x20000001 | 68    | 472     | 924    |
| Unity.Timeline.dll                               | 0x20000001 | 129   | 891     | 392    |
| Firebase.App.dll                                 | 0x20000001 | 61    | 785     | 181    |
| UnityEngine.ParticleSystemModule.dll             | 0x20000001 | 86    | 1050    | 377    |
| UnityEngine.IMGUIModule.dll                      | 0x20000001 | 41    | 500     | 332    |
| UnityEngine.AnimationModule.dll                  | 0x20000001 | 70    | 838     | 236    |
| IFix.Core.dll                                    | 0x20000001 | 47    | 210     | 333    |
| UnityEngine.AndroidJNIModule.dll                 | 0x20000001 | 26    | 522     | 77     |
| System.Core.dll                                  | 0x20000001 | 54    | 401     | 238    |
| UnityEngine.dll                                  | 0x20000001 | 2     | 1       | 0      |
| UnityEngine.PhysicsModule.dll                    | 0x20000001 | 34    | 508     | 138    |
| ECAPackage.dll                                   | 0x20000001 | 51    | 290     | 183    |
| UnityEngine.PropertiesModule.dll                 | 0x20000001 | 105   | 267     | 91     |
| UnityEngine.AudioModule.dll                      | 0x20000001 | 35    | 256     | 66     |
| Firebase.Crashlytics.dll                         | 0x20000001 | 29    | 242     | 88     |
| Firebase.Messaging.dll                           | 0x20000001 | 26    | 291     | 75     |
| Firebase.Analytics.dll                           | 0x20000001 | 19    | 196     | 152    |
| Firebase.Platform.dll                            | 0x20000001 | 42    | 209     | 89     |
| UnityEngine.UnityWebRequestModule.dll            | 0x20000001 | 16    | 132     | 92     |
| UnityEngine.TextCoreFontEngineModule.dll         | 0x20000001 | 24    | 115     | 137    |
| UnityEngine.TextRenderingModule.dll              | 0x20000001 | 16    | 114     | 85     |
| UnityEngine.UIModule.dll                         | 0x20000001 | 10    | 121     | 14     |
| UnityEngine.InputLegacyModule.dll                | 0x20000001 | 17    | 120     | 70     |
| UnityEngine.VideoModule.dll                      | 0x20000001 | 16    | 138     | 45     |
| UnityEngine.Physics2DModule.dll                  | 0x20000001 | 15    | 77      | 43     |
| Mono.Security.dll                                | 0x20000001 | 11    | 63      | 13     |
| System.Xml.dll                                   | 0x20000001 | 20    | 40      | 151    |
| UnityEngine.TerrainModule.dll                    | 0x20000001 | 14    | 39      | 34     |
| UnityEngine.SharedInternalsModule.dll            | 0x20000001 | 30    | 67      | 39     |
| UnityEngine.AssetBundleModule.dll                | 0x20000001 | 7     | 26      | 0      |
| UnityEngine.DirectorModule.dll                   | 0x20000001 | 2     | 61      | 3      |
| UnityEngine.UnityWebRequestWWWModule.dll         | 0x20000001 | 2     | 12      | 4      |
| UnityEngine.VehiclesModule.dll                   | 0x20000001 | 3     | 29      | 8      |
| UnityEngine.JSONSerializeModule.dll              | 0x20000001 | 2     | 6       | 0      |
| UnityEngine.UnityWebRequestAssetBundleModule.dll | 0x20000001 | 3     | 9       | 0      |
| UnityEngine.UnityWebRequestAudioModule.dll       | 0x20000001 | 3     | 9       | 1      |
| UnityEngine.UnityWebRequestTextureModule.dll     | 0x20000001 | 3     | 9       | 2      |
| UnityEngine.AIModule.dll                         | 0x20000001 | 4     | 8       | 1      |
| UnityEngine.ImageConversionModule.dll            | 0x20000001 | 2     | 6       | 0      |
| UnityEngine.SpriteMaskModule.dll                 | 0x20000001 | 2     | 19      | 0      |
| UnityEngine.TilemapModule.dll                    | 0x20000001 | 3     | 0       | 0      |
| UnityEngine.GridModule.dll                       | 0x20000001 | 2     | 0       | 0      |
| UnityEngine.ScreenCaptureModule.dll              | 0x20000001 | 3     | 2       | 4      |
| UnityEngine.SpriteShapeModule.dll                | 0x20000001 | 2     | 0       | 0      |
| System.Configuration.dll                         | 0x20000001 | 10    | 17      | 4      |
| UnityWebSocket.Runtime.dll                       | 0x20000001 | 3     | 2       | 5      |
| __Generated                                      | 0x20000000 | 5     | 3       | 0      |

## 4. Namespaces (all 298)

| namespace                                                                    | types |
|------------------------------------------------------------------------------|-------|
| <global>                                                                     | 13003 |
| COW                                                                          | 12742 |
| proto                                                                        | 3927  |
| message                                                                      | 3590  |
| COW.GamePlay                                                                 | 3072  |
| tcp                                                                          | 725   |
| UnityEngine.UIElements                                                       | 556   |
| UnityEngine                                                                  | 536   |
| COW.Gameplay.UGC                                                             | 518   |
| GCommon                                                                      | 503   |
| System                                                                       | 303   |
| COW.GamePlay.UGCRuntime                                                      | 259   |
| System.Reflection                                                            | 125   |
| COW.Gameplay.UGC.BlockEdit                                                   | 95    |
| System.Security.Cryptography                                                 | 87    |
| UnityEngine.Timeline                                                         | 83    |
| COW.Graphics                                                                 | 79    |
| Spine                                                                        | 78    |
| UnityEngine.Rendering                                                        | 74    |
| System.Collections.Generic                                                   | 69    |
| UMA                                                                          | 68    |
| System.Threading                                                             | 67    |
| UnityEngine.UI                                                               | 67    |
| Spine.Unity                                                                  | 61    |
| COW.HUD                                                                      | 60    |
| UnityEngine.TextCore.Text                                                    | 60    |
| System.Runtime.Serialization.Formatters.Binary                               | 56    |
| UnityEngine.UIElements.UIR                                                   | 56    |
| System.IO                                                                    | 53    |
| System.Runtime.CompilerServices                                              | 52    |
| TsiU                                                                         | 52    |
| System.Globalization                                                         | 52    |
| GarenaMSDK                                                                   | 50    |
| System.Runtime.InteropServices                                               | 50    |
| FFVoice                                                                      | 49    |
| System.Runtime.Remoting.Messaging                                            | 46    |
| ProtoBuf                                                                     | 44    |
| System.Threading.Tasks                                                       | 43    |
| System.Runtime.Serialization                                                 | 42    |
| ZXing                                                                        | 42    |
| ProtoBuf.Serializers                                                         | 42    |
| UnityEngine.EventSystems                                                     | 40    |
| System.Text                                                                  | 39    |
| Cinemachine                                                                  | 37    |
| ZXing.Client.Result                                                          | 37    |
| ReactUI                                                                      | 34    |
| ZXing.OneD                                                                   | 34    |
| ECAPackage                                                                   | 33    |
| Unity.Properties                                                             | 33    |
| COW.Gameplay                                                                 | 31    |
| System.Runtime.Remoting                                                      | 30    |
| GCommon.Audio                                                                | 29    |
| Firebase                                                                     | 29    |
| IFix.Core                                                                    | 29    |
| System.Text.RegularExpressions                                               | 27    |
| UnityEngine.Animations                                                       | 27    |
| System.Security.Cryptography.X509Certificates                                | 26    |
| UnityEngine.Playables                                                        | 26    |
| System.Net.Sockets                                                           | 26    |
| UnityEngine.Events                                                           | 25    |
| UnityEngine.UIElements.StyleSheets                                           | 24    |
| LitJson                                                                      | 23    |
| COW.Audio                                                                    | 23    |
| ZXing.QrCode.Internal                                                        | 23    |
| UMA.Simple                                                                   | 22    |
| System.Reflection.Emit                                                       | 22    |
| System.Collections                                                           | 22    |
| UnityEngine.Yoga                                                             | 22    |
| ZXing.PDF417.Internal                                                        | 22    |
| System.ComponentModel                                                        | 21    |
| COW.OpSysExt                                                                 | 20    |
| RootMotion.FinalIK                                                           | 20    |
| ZXing.OneD.RSS.Expanded.Decoders                                             | 20    |
| UnityEngine.Bindings                                                         | 20    |
| ZXing.Common                                                                 | 19    |
| System.Net.Configuration                                                     | 19    |
| Unity.Properties.Internal                                                    | 19    |
| ICSharpCode.SharpZipLib.Zip                                                  | 18    |
| COW.DynamicCombiner                                                          | 18    |
| Mono                                                                         | 18    |
| UnityEngine.TextCore.LowLevel                                                | 18    |
| InterApp                                                                     | 17    |
| Unity.Collections                                                            | 17    |
| Unity.Collections.LowLevel.Unsafe                                            | 17    |
| Firebase.Platform                                                            | 17    |
| COW.UGCHudEdit                                                               | 16    |
| RootMotion                                                                   | 16    |
| ZXing.Datamatrix.Encoder                                                     | 16    |
| ProtoBuf.Meta                                                                | 16    |
| System.Net                                                                   | 16    |
| System.Diagnostics                                                           | 15    |
| UnityEngine.Networking                                                       | 15    |
| AppsFlyerSDK                                                                 | 14    |
| System.Runtime.Remoting.Contexts                                             | 14    |
| System.Runtime.Remoting.Channels                                             | 14    |
| System.Resources                                                             | 14    |
| UnityEngine.Experimental.GlobalIllumination                                  | 14    |
| Firebase.Crashlytics                                                         | 14    |
| Firebase.Messaging                                                           | 14    |
| DecalAtlas                                                                   | 13    |
| RuntimeGizmos                                                                | 12    |
| Cinemachine.Utility                                                          | 12    |
| GCommon.Loc                                                                  | 12    |
| IFix                                                                         | 12    |
| SimpleJSON                                                                   | 11    |
| VoxelBusters.ReplayKit                                                       | 11    |
| UnityEngine.UIElements.Experimental                                          | 11    |
| UnityEngine.Experimental.Rendering                                           | 11    |
| ZXing.Aztec.Internal                                                         | 11    |
| System.Linq                                                                  | 11    |
| ICSharpCode.SharpZipLib.Zip.Compression                                      | 10    |
| PrefabEvolution                                                              | 10    |
| COW.PotentiallyVisible                                                       | 10    |
| Mono.Globalization.Unicode                                                   | 10    |
| UnityEngine.UIElements.StyleSheets.Syntax                                    | 10    |
| UnityEngine.UIElements.Internal                                              | 10    |
| UnityEngine.Video                                                            | 10    |
| GCommon.Trails                                                               | 9     |
| System.Security                                                              | 9     |
| System.Runtime.Remoting.Activation                                           | 9     |
| Spine.Unity.Playables                                                        | 9     |
| Unity.Profiling                                                              | 9     |
| UnityEngine.SceneManagement                                                  | 9     |
| System.Configuration                                                         | 9     |
| System.Xml                                                                   | 9     |
| VoxelBusters.ReplayKit.Internal                                              | 8     |
| UMACharacterSystem                                                           | 8     |
| System.Buffers                                                               | 8     |
| UnityEngine.PlayerLoop                                                       | 8     |
| UnityEngine.Android                                                          | 8     |
| UnityEngine.Audio                                                            | 8     |
| Firebase.Analytics                                                           | 8     |
| LumenWorks.Framework.IO.Csv                                                  | 7     |
| GCommon.CommandPattern                                                       | 7     |
| Mono.Security                                                                | 7     |
| Mono.Security.Cryptography                                                   | 7     |
| System.Runtime.Remoting.Lifetime                                             | 7     |
| Unity.IO.LowLevel.Unsafe                                                     | 7     |
| ICSharpCode.SharpZipLib.Encryption                                           | 6     |
| UnityStandardAssets.CrossPlatformInput                                       | 6     |
| COW.DynamicPVS                                                               | 6     |
| Beebyte.Obfuscator                                                           | 6     |
| UnityEngineInternal                                                          | 6     |
| ZXing.PDF417                                                                 | 6     |
| ZXing.OneD.RSS                                                               | 6     |
| ZXing.Datamatrix.Internal                                                    | 6     |
| GAudio.Tools                                                                 | 5     |
| ICSharpCode.SharpZipLib.Zip.Compression.Streams                              | 5     |
| AnoSDKNamespace                                                              | 5     |
| COW.TimelineEvents                                                           | 5     |
| Internal.Runtime.Augments                                                    | 5     |
| System.Runtime.Remoting.Metadata                                             | 5     |
| System.Runtime.ConstrainedExecution                                          | 5     |
| System.IO.Enumeration                                                        | 5     |
| System.Diagnostics.Tracing                                                   | 5     |
| Lean.Touch                                                                   | 5     |
| Unity.Jobs                                                                   | 5     |
| UnityEngine.Scripting                                                        | 5     |
| ZXing.Rendering                                                              | 5     |
| ProtoBuf.Compiler                                                            | 5     |
| UnityEngine.TextCore                                                         | 5     |
| OrbCreationExtensions                                                        | 4     |
| ICSharpCode.SharpZipLib.GZip                                                 | 4     |
| Cinemachine.Timeline                                                         | 4     |
| COW.CustomPVS                                                                | 4     |
| GooglePlayInstant                                                            | 4     |
| Microsoft.Win32.SafeHandles                                                  | 4     |
| System.Threading.Tasks.Sources                                               | 4     |
| System.Runtime.Remoting.Proxies                                              | 4     |
| System.Numerics                                                              | 4     |
| System.Collections.ObjectModel                                               | 4     |
| UnityEngine.UIElements.UIR.Implementation                                    | 4     |
| XftWeapon                                                                    | 4     |
| AnimationOrTween                                                             | 4     |
| Unity.Jobs.LowLevel.Unsafe                                                   | 4     |
| Unity.IO.Archive                                                             | 4     |
| UnityEngine.U2D                                                              | 4     |
| UnityEngine.Pool                                                             | 4     |
| UnityEngine.Experimental.Playables                                           | 4     |
| BigIntegerLibrary                                                            | 4     |
| ZXing.OneD.RSS.Expanded                                                      | 4     |
| ZXing.Common.ReedSolomon                                                     | 4     |
| ZXing.Aztec                                                                  | 4     |
| System.IO.Compression                                                        | 4     |
| UnityEngine.UI.CoroutineTween                                                | 4     |
| UnityEngine.TerrainUtils                                                     | 4     |
| WorldStreamer                                                                | 3     |
| ICSharpCode.SharpZipLib.Checksums                                            | 3     |
| FFNetwork                                                                    | 3     |
| UnityStandardAssets.CrossPlatformInput.PlatformSpecific                      | 3     |
| AmplifyColor                                                                 | 3     |
| GCommon.Checker                                                              | 3     |
| GCommon.DevicePerf                                                           | 3     |
| Mono.Math.Prime                                                              | 3     |
| System.Runtime.Versioning                                                    | 3     |
| System.Runtime.Serialization.Formatters                                      | 3     |
| System.Runtime.ExceptionServices                                             | 3     |
| System.Collections.Concurrent                                                | 3     |
| Unity                                                                        | 3     |
| Unity.IL2CPP.CompilerServices                                                | 3     |
| Unity.Profiling.LowLevel.Unsafe                                              | 3     |
| UnityEngine.Networking.PlayerConnection                                      | 3     |
| UnityEngine.Internal                                                         | 3     |
| UnityEngine.Assertions                                                       | 3     |
| ZXing.QrCode                                                                 | 3     |
| ZXing.PDF417.Internal.EC                                                     | 3     |
| ZXing.Multi                                                                  | 3     |
| ZXing.Maxicode.Internal                                                      | 3     |
| ZXing.Datamatrix                                                             | 3     |
| ZXing.Common.Detector                                                        | 3     |
| Firebase.Unity                                                               | 3     |
| Firebase.Platform.Default                                                    | 3     |
| System.Xml.Schema                                                            | 3     |
| Microsoft.CodeAnalysis                                                       | 2     |
| VoxelBusters.ReplayKit.Common.DesignPatterns                                 | 2     |
| ICSharpCode.SharpZipLib.Core                                                 | 2     |
| ffantihack                                                                   | 2     |
| proto.Login                                                                  | 2     |
| COW.GGC                                                                      | 2     |
| COW.RemoteNotifications                                                      | 2     |
| COW.Location                                                                 | 2     |
| COW.Gameplay.LevelObject                                                     | 2     |
| COW.GamePlay.UGCRuntime.Generate                                             | 2     |
| GCommon.Obfuscate                                                            | 2     |
| GCommon.Audio.VolumeMonitor                                                  | 2     |
| GarenaMSDKUnity.GMSDK                                                        | 2     |
| Mono.Xml                                                                     | 2     |
| Mono.Math                                                                    | 2     |
| Mono.Math.Prime.Generator                                                    | 2     |
| Internal.Cryptography                                                        | 2     |
| System.Security.Permissions                                                  | 2     |
| System.Runtime                                                               | 2     |
| System.Runtime.Remoting.Services                                             | 2     |
| System.Configuration.Assemblies                                              | 2     |
| SharpJson                                                                    | 2     |
| Spine.Collections                                                            | 2     |
| Unity.Profiling.Memory                                                       | 2     |
| Unity.Burst                                                                  | 2     |
| JetBrains.Annotations                                                        | 2     |
| UnityEngine.Scripting.APIUpdating                                            | 2     |
| UnityEngine.LowLevel                                                         | 2     |
| UnityEngine.Experimental.U2D                                                 | 2     |
| ZXing.Multi.QrCode.Internal                                                  | 2     |
| System.Net.Security                                                          | 2     |
| UnityEngine.AI                                                               | 2     |
| UnityEngine.Tilemaps                                                         | 2     |
| Unity.IL2CPP.Metadata                                                        | 2     |
| MeshCombiner                                                                 | 1     |
| FF_TA                                                                        | 1     |
| GAudio.Core                                                                  | 1     |
| UMA.PoseTools                                                                | 1     |
| ICSharpCode.SharpZipLib                                                      | 1     |
| LumenWorks.Framework.IO.Csv.Resources                                        | 1     |
| AFMiniJSON                                                                   | 1     |
| FFTools                                                                      | 1     |
| ECA                                                                          | 1     |
| COW.UI                                                                       | 1     |
| COW.Extensions                                                               | 1     |
| COW.Gameplay.MultiplayerGame                                                 | 1     |
| COW.EditorTool                                                               | 1     |
| GCommon.Utillities                                                           | 1     |
| GCommon.ClientProtection                                                     | 1     |
| AOFields                                                                     | 1     |
| <PrivateImplementationDetails>{F91F3649-E3FB-47FE-99F1-49AD8A315CB2}LOkWPANW | 1     |
| <PrivateImplementationDetails>{9a068e08-776e-4a7c-bf18-f4d473fb1a09}         | 1     |
| <PrivateImplementationDetails>{C98A02B7-1A33-4BD7-80E8-18D889AF6409}         | 1     |
| Mono.Interop                                                                 | 1     |
| Microsoft.Win32                                                              | 1     |
| Internal.Threading.Tasks.Tracing                                             | 1     |
| System.Security.Policy                                                       | 1     |
| System.Security.Principal                                                    | 1     |
| System.Numerics.Hashing                                                      | 1     |
| System.Diagnostics.Contracts                                                 | 1     |
| System.Buffers.Binary                                                        | 1     |
| System.Buffers.Text                                                          | 1     |
| Spine.Unity.AnimationTools                                                   | 1     |
| Spine.Unity.Deprecated                                                       | 1     |
| ArabicSupport                                                                | 1     |
| AOT                                                                          | 1     |
| Unity.Profiling.LowLevel                                                     | 1     |
| Unity.Burst.LowLevel                                                         | 1     |
| UnityEngine._Scripting.APIUpdating                                           | 1     |
| UnityEngine.Sprites                                                          | 1     |
| UnityEngine.Profiling                                                        | 1     |
| UnityEngine.Serialization                                                    | 1     |
| ZXing.Multi.QrCode                                                           | 1     |
| ZXing.Maxicode                                                               | 1     |
| ZXing.IMB                                                                    | 1     |
| Mono.Util                                                                    | 1     |
| System.CodeDom.Compiler                                                      | 1     |
| System.Collections.Specialized                                               | 1     |
| System.Net.NetworkInformation                                                | 1     |
| UnityEngine.UI.Collections                                                   | 1     |
| Firebase.Internal                                                            | 1     |
| UnityEngine.ParticleSystemJobs                                               | 1     |
| UnityEngine.Experimental.Audio                                               | 1     |
| UnityEngine.Experimental.Video                                               | 1     |
| System.Xml.Serialization                                                     | 1     |

## 5. String literals

51,009 literals, all plaintext, 70 URLs on 41 domains.

Domains:

- `185753624591-369kjq2nk2rqt7bat4uhim8cds7gpl6t.apps.googleusercontent.com`
- `185753624591-3sg2arfuus5i1anc2jcfarepnf6cdlaq.apps.googleusercontent.com`
- `185753624591-8k040j3r5do6qdeo8e75iq8rhn2arkg1.apps.googleusercontent.com`
- `335179794868-9hgemdo9krfhac2h8hgneek8qkbcovgb.apps.googleusercontent.com`
- `335179794868-k9673g0h6r9gkjkof7lfgtbj5phkh1u2.apps.googleusercontent.com`
- `335179794868-sn7qua1tv0n4k5k1metd3to99fv8qbaj.apps.googleusercontent.com`
- `686416465306-8rr5d4kujnssnf36n8vr7i5cuavgtt24.apps.googleusercontent.com`
- `686416465306-jbu4o0elbujrb495khcf880v0mv1vshd.apps.googleusercontent.com`
- `686416465306-o5iltdp6v8p8s5kcqdqjtlvntirssd4o.apps.googleusercontent.com`
- `android.net`
- `apps.apple.com`
- `chars.intro.ind.freefiremobile.com`
- `chars.intro.sea.freefiremobile.com`
- `chars.intro.us.freefiremobile.com`
- `connect.garena.com`
- `dl.castle.freefiremobile.com`
- `dl.dir.freefiremobile.com`
- `ffinddownload.freefiremobile.com`
- `ffshare.garena.com`
- `freefiremobile-a.akamaihd.net`
- `freefiremobile.com`
- `hq1.appsflyer.com`
- `java.io`
- `maps.google.com`
- `noleak.cdn.freefiremobile.com`
- `play.google.com`
- `sbt-auth.garenanow.com`
- `schemas.microsoft.com`
- `stackoverflow.com`
- `testconnect.garena.com`
- `version-internal.garenanow.com`
- `version.common.redflamenco.com`
- `www.apple.com`
- `www.facebook.com`
- `www.freefiremobile.com`
- `www.garena.sg`
- `www.gstatic.com`
- `www.w3.org`
- `www.youtube.com`
- `zxing.net`
- `zxingnet.codeplex.com`

Notable URLs:

- `http://play.google.com/store/apps/details?id=com.dts.freefireth`
- `http://www.freefiremobile.com/`
- `http://www.freefiremobile.com/mobile/ff/deeplink`
- `http://www.freefiremobile.com/mobile/ff/deeplink?action=reunion&uid=`
- `https://chars.intro.ind.freefiremobile.com/api/avatar?region=`
- `https://chars.intro.sea.freefiremobile.com/api/avatar?region=`
- `https://chars.intro.us.freefiremobile.com/api/avatar?region=`
- `https://dangky.ff.garena.vn/?utm_source=client`
- `https://dl-tata.freefireind.in/common/OB43/CSH/UGC/cdn1.png`
- `https://dl-tata.freefireind.in/common/OB49/CSH/UGC/AutoTranslationSetting.png`
- `https://dl.dir.freefiremobile.com/common/OB41/CSH/UGCTemplate/CustomEvent_Max_Mission_close_btn.png`
- `https://dl.dir.freefiremobile.com/common/OB43/CSH/UGC/cdn.png`
- `https://dl.dir.freefiremobile.com/common/OB43/CSH/UGC/cdn1.png`
- `https://dl.dir.freefiremobile.com/common/OB44/CSH/UGC/newmission/CustomEvent_Max_Mission_border1.png`
- `https://dl.dir.freefiremobile.com/common/OB48/CSH/Paloma_CDN.png`
- `https://dl.dir.freefiremobile.com/common/OB48/CSH/UI_HC_Normal_Background.jpg`
- `https://dl.dir.freefiremobile.com/common/OB49/CSH/UGC/AutoTranslationSetting.png`
- `https://dl.dir.freefiremobile.com/common/OB55/CSH/LWHonorChallenge/LWHonorChallenge.ktx`
- `https://ffinddownload.freefiremobile.com/`
- `https://ffshare.garena.com/`
- `https://freefiremobile-a.akamaihd.net/common/OB12/loading/temproryCDN.jpg`
- `https://freefiremobile-a.akamaihd.net/common/OB17/mode/Rank_BG.png`
- `https://freefiremobile-a.akamaihd.net/common/OB23/version/Patch_Bg.png`
- `https://freefiremobile-a.akamaihd.net/common/OB23/version/Patch_Max_Bg_`
- `https://freefiremobile-a.akamaihd.net/common/OB27/mode/Bomb.jpg`
- `https://hq1.appsflyer.com/gdpr/opengdpr_requests?api_token=`
- `https://noleak.cdn.freefiremobile.com/pr/ABHotUpdates/testVoiceCDN/canNotHelp.wav`
- `https://sbt-auth.garenanow.com/`
- `https://testconnect.garena.com/`
- `https://version-internal.garenanow.com/sbt/`
- `https://version-internal.garenanow.com/sbt/ABHotUpdates/`
- `https://version-internal.garenanow.com/sbt/ABHotUpdates/IconCDN/`
- `https://www.garena.sg/privacy`
- `https://www.garena.sg/privacy[u]`

## 6. ELF layout

## Segments

| # | type | flags | file off | vaddr | filesz | memsz |
|---|---|---|---|---|---|---|
| 0 | PHDR | R | 0x40 | 0x40 | 0x230 | 0x230 |
| 1 | LOAD | R | 0x0 | 0x0 | 0x32229d4 | 0x32229d4 |
| 2 | LOAD | RX | 0x32229d4 | 0x32269d4 | 0x71f171c | 0x71f171c |
| 3 | LOAD | RW | 0xa4140f0 | 0xa41c0f0 | 0x49d458 | 0x49d458 |
| 4 | LOAD | RW | 0xa8b1548 | 0xa8bd548 | 0x6bc9d8 | 0x908718 |
| 5 | DYNAMIC | RW | 0xa720e18 | 0xa728e18 | 0x200 | 0x200 |
| 6 | GNU_RELRO | R | 0xa4140f0 | 0xa41c0f0 | 0x49d458 | 0x49df10 |
| 7 | GNU_EH_FRAME | R | 0x213d56c | 0x213d56c | 0x37e2f4 | 0x37e2f4 |
| 8 | GNU_STACK | RW | 0x0 | 0x0 | 0x0 | 0x0 |
| 9 | NOTE | R | 0xa721018 | 0xa729018 | 0x24 | 0x24 |
| 10 | LOAD | RX | 0xaf70000 | 0xb1c8000 | 0x3370 | 0x3370 |
| 11 | LOAD | RW | 0xaf70000 | 0xb1cc000 | 0x3660 | 0x4000 |
| 12 | LOAD | RW | 0xaf70000 | 0xb1d0000 | 0x4470 | 0x447d |
| 13 | LOAD | RW | 0xaf74000 | 0xb1d8000 | 0x103f0 | 0x103f0 |

## Sections

| # | name | type | addr | off | size |
|---|---|---|---|---|---|
| 0 |  | NULL | 0x0 | 0x0 | 0x0 |
| 1 | .note.android.ident | NOTE | 0x17701ec | 0x17701ec | 0x98 |
| 2 | .note.gnu.build-id | NOTE | 0xa729018 | 0xa721018 | 0x24 |
| 3 | .dynsym | DYNSYM | 0xb1d8470 | 0xaf74470 | 0xfeb8 |
| 4 | .gnu.version | VERSYM | 0x100b0 | 0x100b0 | 0x1520 |
| 5 | .gnu.version_r | 0x6ffffffe | 0x115d0 | 0x115d0 | 0x60 |
| 6 | .gnu.hash | GNU_HASH | 0x11630 | 0x11630 | 0x3f0c |
| 7 | .hash | HASH | 0x1553c | 0x1553c | 0x5488 |
| 8 | .dynstr | STRTAB | 0x1754338 | 0x1754338 | 0x1beb1 |
| 9 | .rela.dyn | RELA | 0x1a9c8 | 0x1a9c8 | 0x1739970 |
| 10 | .rela.plt | RELA | 0x350 | 0x350 | 0x1c98 |
| 11 | .gcc_except_table | PROGBITS | 0x1771490 | 0x1771490 | 0x1d8d7c |
| 12 | .rodata | PROGBITS | 0x194a210 | 0x194a210 | 0x7f335b |
| 13 | .eh_frame_hdr | PROGBITS | 0x213d56c | 0x213d56c | 0x37e2f4 |
| 14 | .eh_frame | PROGBITS | 0x24bb860 | 0x24bb860 | 0xd67174 |
| 15 | .text | PROGBITS | 0x32269d4 | 0x32229d4 | 0x71ef1f0 |
| 16 | .plt | PROGBITS | 0xa415bd0 | 0xa411bd0 | 0x2520 |
| 17 | .data.rel.ro | PROGBITS | 0xa41c0f0 | 0xa4140f0 | 0x30cce8 |
| 18 | .fini_array | FINI_ARRAY | 0xa728dd8 | 0xa720dd8 | 0x10 |
| 19 | .dynamic | DYNAMIC | 0xa728e18 | 0xa720e18 | 0x200 |
| 20 | .got | PROGBITS | 0xa729080 | 0xa721080 | 0x18f230 |
| 21 | .got.plt | PROGBITS | 0xa8b82b0 | 0xa8b02b0 | 0x1298 |
| 22 | .data | PROGBITS | 0xa8bd548 | 0xa8b1548 | 0x6bc9d8 |
| 23 | .shstrtab | STRTAB | 0x0 | 0xaf6df20 | 0x113 |


## 7. Dynamic section

- NEEDED: liblog.so, libm.so, libdl.so, libc.so, libstdc++.so, libanort.so
- DT_INIT: `0xb1ca42c` — inside the grafted stub (`init_in_stub=True`)
- DT_FLAGS_1: 1 (now / no lazy binding)

## 8. Symbol table condition

- 2,717 entries, 311 undefined imports, 2,406 defined
- `sh_info` = 1 (locals after index 1 is invalid), 40 entries reference section 24, which does not exist (only 0–23)
- defined entries have `st_name = 0` (nameless) and encoded values: a constant dword `0x0a000000`, then a section-relative address carrying a `0x80000000` flag, then the size
- `.hash` (nchain 2704) and `.gnu.hash` (symoffset 298) were regenerated to match that table
- conclusion: the dynamic symbol table was produced by the packer, not by the linker; the original exported names survive only as unreferenced strings in `.dynstr`

## 9. The grafted stub

- PT_LOAD file `0xaf70000` → vaddr `0xb1c8000`, filesz `0x3370`, memsz `0x3370`
- PT_LOAD file `0xaf70000` → vaddr `0xb1cc000`, filesz `0x3660`, memsz `0x4000`
- PT_LOAD file `0xaf70000` → vaddr `0xb1d0000`, filesz `0x4470`, memsz `0x447d`
- PT_LOAD file `0xaf74000` → vaddr `0xb1d8000`, filesz `0x103f0`, memsz `0x103f0`

Strings in the grafted region (all):

- `#H#J#S#G#D#S#B#`
- `#T#J#S#G#V#L#B#`
- `#U#I#N#F#P#A#F#`
- `*)ACQ?`
- `*D*S*V*M*Q*B*D*`
- `*E*R*A*G*D*L*J*`
- `*H*J*S*G*D*S*B*`
- `*T*J*S*G*V*L*B*`
- `*U*I*N*F*P*A*F*`
- `-*#E#R#A#G#D#L#J#`
- `.dynstr`
- `.dynsym`
- `.rodata`
- `111TIUYUPOIder0`
- `12479018`
- `222puIO09OIder0`
- `5eca847c90E9A4C`
- `6dcac02499E9F51`
- `Android`
- `BBMG311DIS12IMP`
- `BBMG311ENC12IAI`
- `BBMG311OOKbaHSI`
- `BBMG311OOKbaIMP`
- `EBE920BBZR0K91FU`
- `EEMG311DIS12IMP`
- `EEMG311ENC12IAI`
- `EEMG311OOKbaHSI`
- `EEMG311OOKbaIMP`
- `ELF_HOOK_BRIDGE_InitializeAllMethodMetadata`
- `ELF_HOOK_BRIDGE_InitializeMethodMetadata`
- `ELF_HOOK_BRIDGE_InitializeRuntimeMetadata`
- `ELF_HOOK_BRIDGE_JNI_OnLoad`
- `ELF_HOOK_BRIDGE_Java_com_epicgames_ue4_VolumeReceiver_volumeChanged`
- `ELF_HOOK_BRIDGE_LoadMetadataFile`
- `ELF_HOOK_BRIDGE_MetadataCache_Register`
- `ELF_HOOK_BRIDGE_UE4_FPakInfo_Serialize`
- `ELF_HOOK_BRIDGE_cocos2d_JNI_OnLoad`
- `ELF_HOOK_BRIDGE_il2cpp_init`
- `ELF_HOOK_BRIDGE_il2cpp_runtime_invoke`
- `ELF_HOOK_BRIDGE_unity_fileaccessor_read`
- `ELF_HOOK_BRIDGE_unity_fileaccessor_read_before2020`
- `ELF_HOOK_InitializeAllMethodMetadata`
- `ELF_HOOK_InitializeMethodMetadata`
- `ELF_HOOK_InitializeRuntimeMetadata`
- `ELF_HOOK_JNI_OnLoad`
- `ELF_HOOK_Java_com_epicgames_ue4_VolumeReceiver_volumeChanged`
- `ELF_HOOK_LoadMetadataFile`
- `ELF_HOOK_MetadataCache_Register`
- `ELF_HOOK_UE4_FPakInfo_Serialize`
- `ELF_HOOK_cocos2d_JNI_OnLoad`
- `ELF_HOOK_il2cpp_init`
- `ELF_HOOK_il2cpp_runtime_invoke`
- `ELF_HOOK_unity_fileaccessor_read`
- `ELF_HOOK_unity_fileaccessor_read_before2020`
- `OAE920BBZR0K91FU`
- `VERS_1.1`
- `__cxa_atexit`
- `__cxa_finalize`
- `__errno`
- `__stack_chk_fail`
- `b2tHZk9PT05PT09OhK8JSoSvCUs=`
- `g_acf_array`
- `g_aco_array`
- `getpagesize`
- `libUE4.so`
- `libUnreal.so`
- `libanort.so`
- `libc.so`
- `libcocos2dlua.so`
- `libdl.so`
- `libil2cpp.so`
- `liblog.so`
- `libm.so`
- `libmono.so`
- `libmonobdwgc-2.0.so`
- `libstdc++.so`
- `libunity.so`
- `libunpacker_16k_align.so`
- `mb:%s:%p`
- `mprotect`
- `strlen`
- `strncmp`
- `stub_close`
- `stub_decrypt_elf`
- `stub_dlsym`
- `stub_fclose`
- `stub_fopen`
- `stub_fread`
- `stub_fwrite`
- `stub_gettimeofday`
- `stub_mmap`
- `stub_munmap`
- `stub_read`
- `stub_recv`
- `stub_recvfrom`
- `stub_send`
- `stub_sendto`
- `stub_settimeofday`
- `stub_strchr`
- `stub_strcmp`
- `stub_strlen`
- `stub_strrchr`
- `stub_strstr`
- `stub_time`
- `stub_write`
- `ui:is_tplk2=1`
- `vsnprintf`
- `xxxxXXXXxxxx`
- `y(qb9i`

## 10. Hook surface (26 names)

- `ELF_HOOK_BRIDGE_InitializeAllMethodMetadata`
- `ELF_HOOK_BRIDGE_InitializeMethodMetadata`
- `ELF_HOOK_BRIDGE_InitializeRuntimeMetadata`
- `ELF_HOOK_BRIDGE_JNI_OnLoad`
- `ELF_HOOK_BRIDGE_Java_com_epicgames_ue4_VolumeReceiver_volumeChanged`
- `ELF_HOOK_BRIDGE_LoadMetadataFile`
- `ELF_HOOK_BRIDGE_MetadataCache_Register`
- `ELF_HOOK_BRIDGE_UE4_FPakInfo_Serialize`
- `ELF_HOOK_BRIDGE_cocos2d_JNI_OnLoad`
- `ELF_HOOK_BRIDGE_il2cpp_init`
- `ELF_HOOK_BRIDGE_il2cpp_runtime_invoke`
- `ELF_HOOK_BRIDGE_unity_fileaccessor_read`
- `ELF_HOOK_BRIDGE_unity_fileaccessor_read_before2020`
- `ELF_HOOK_InitializeAllMethodMetadata`
- `ELF_HOOK_InitializeMethodMetadata`
- `ELF_HOOK_InitializeRuntimeMetadata`
- `ELF_HOOK_JNI_OnLoad`
- `ELF_HOOK_Java_com_epicgames_ue4_VolumeReceiver_volumeChanged`
- `ELF_HOOK_LoadMetadataFile`
- `ELF_HOOK_MetadataCache_Register`
- `ELF_HOOK_UE4_FPakInfo_Serialize`
- `ELF_HOOK_cocos2d_JNI_OnLoad`
- `ELF_HOOK_il2cpp_init`
- `ELF_HOOK_il2cpp_runtime_invoke`
- `ELF_HOOK_unity_fileaccessor_read`
- `ELF_HOOK_unity_fileaccessor_read_before2020`

## 11. Anomalies

- 4 PT_LOAD entries share file offset `0xaf70000` but map to different vaddrs (`0xb1c8000`, `0xb1cc000`, `0xb1d0000`) — impossible for a linker, normal for an appended stub
- `DT_INIT` (`0xb1ca42c`) executes stub code before any Unity code
- `.dynsym` lives in the grafted segment (`0xb1d8470`), not next to `.dynstr`
- 40 dynamic symbols point past the section table; 2,366 defined symbols are nameless
- `.text` is intact: entropy 6.69, valid AArch64 at the entry point `0x32269d4`, so code was not encrypted in place; the `stub_decrypt_elf` path covers an embedded payload, not `.text`

## 12. What this means

- The metadata is undefended: names, namespaces, signatures and literals are directly readable, so a full managed-code recovery (Il2CppDumper / Cpp2IL with matching dummy DLLs) needs no special work.
- The `.so` carries an ELF packer/hook layer whose purpose is to intercept runtime entry points (`il2cpp_init`, `il2cpp_runtime_invoke`, `InitializeAllMethodMetadata`, `LoadMetadataFile`, `unity_fileaccessor_read`) and, for other engine targets, `JNI_OnLoad`, UE4 `FPakInfo_Serialize`, cocos2d `JNI_OnLoad`. It also handles Android 15 16 KB page alignment (`libunpacker_16k_align.so`).
- Not established: that these two files are the same build (would need the code-registration table), and the exact Unity editor version (v31 is the 2022.x-generation layout; neither file stores a version string).

## 13. Artifacts

| file | contents |
|---|---|
| `out/summary.json` | metadata totals and section map |
| `out/header.tsv` | 31 metadata sections: offset, size, end |
| `out/assemblies.tsv` | 56 assemblies with type/method/field counts |
| `out/namespaces.tsv` | all 298 namespaces with type counts |
| `out/types.tsv` | all 43,627 types (assembly, namespace, name, counts, token) |
| `out/methods.tsv.gz` | all 336,329 methods |
| `out/string_literals.txt` | all 51,009 literals, escaped |
| `out/urls.txt`, `out/domains.txt` | endpoints found in literals |
| `out/elf_report.md`, `out/elf_summary.json` | segments, sections, dynamic tags, stub |
| `tools/*.py` | the read-only parsers used |
