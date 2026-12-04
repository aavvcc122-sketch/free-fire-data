# ELF report: libil2cpp.so

size: 184044016  type: DYN  machine: 0xb7 (AArch64)
entry: 0x32269d4  program headers: 14  sections: 24
original image end: 0xb1c5c60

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

## Dynamic

- NEEDED: liblog.so, libm.so, libdl.so, libc.so, libstdc++.so, libanort.so
- SONAME: libil2cpp.so
- DT_INIT: 0xb1ca42c (section offset 0xaf7242c)
- DT_FLAGS_1: 1
- BIND_NOW: no

## Dynamic symbol table

- entries: 2717  undefined: 311  defined: 2406
- sh_info (first global): 1
- shndx histogram: {0: 311, 12: 268, 15: 1760, 17: 336, 23: 2, 24: 40}
- defined symbols with shndx >= 24: 40
  -  shndx=24 value=0x8070411c0b000000 size=16
  -  shndx=24 value=0x80a0511c0b000000 size=8
  -  shndx=24 value=0x80a83f1c0b000000 size=16
  -  shndx=24 value=0x80883f1c0b000000 size=16
  -  shndx=24 value=0x80983f1c0b000000 size=16
  -  shndx=24 value=0x80c8391c0b000000 size=160
  -  shndx=24 value=0x8080381c0b000000 size=168
  -  shndx=24 value=0x80c83f1c0b000000 size=16
  -  shndx=24 value=0x80483c1c0b000000 size=160
  -  shndx=24 value=0x80b83f1c0b000000 size=16

## Appended region

- LOAD @ file 0xaf70000 -> vaddr 0xb1c8000 filesz 0x3370 memsz 0x3370 flags=5
- LOAD @ file 0xaf70000 -> vaddr 0xb1cc000 filesz 0x3660 memsz 0x4000 flags=6
- LOAD @ file 0xaf70000 -> vaddr 0xb1d0000 filesz 0x4470 memsz 0x447d flags=6
- LOAD @ file 0xaf74000 -> vaddr 0xb1d8000 filesz 0x103f0 memsz 0x103f0 flags=6
- total grafted file bytes: 111,152 across 4 LOADs
- DT_INIT inside grafted region: True

### Strings in grafted region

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

## Hook / anti-cheat references

- ELF_HOOK_*: 26
  - ELF_HOOK_BRIDGE_InitializeAllMethodMetadata
  - ELF_HOOK_BRIDGE_InitializeMethodMetadata
  - ELF_HOOK_BRIDGE_InitializeRuntimeMetadata
  - ELF_HOOK_BRIDGE_JNI_OnLoad
  - ELF_HOOK_BRIDGE_Java_com_epicgames_ue4_VolumeReceiver_volumeChanged
  - ELF_HOOK_BRIDGE_LoadMetadataFile
  - ELF_HOOK_BRIDGE_MetadataCache_Register
  - ELF_HOOK_BRIDGE_UE4_FPakInfo_Serialize
  - ELF_HOOK_BRIDGE_cocos2d_JNI_OnLoad
  - ELF_HOOK_BRIDGE_il2cpp_init
  - ELF_HOOK_BRIDGE_il2cpp_runtime_invoke
  - ELF_HOOK_BRIDGE_unity_fileaccessor_read
  - ELF_HOOK_BRIDGE_unity_fileaccessor_read_before2020
  - ELF_HOOK_InitializeAllMethodMetadata
  - ELF_HOOK_InitializeMethodMetadata
  - ELF_HOOK_InitializeRuntimeMetadata
  - ELF_HOOK_JNI_OnLoad
  - ELF_HOOK_Java_com_epicgames_ue4_VolumeReceiver_volumeChanged
  - ELF_HOOK_LoadMetadataFile
  - ELF_HOOK_MetadataCache_Register
  - ELF_HOOK_UE4_FPakInfo_Serialize
  - ELF_HOOK_cocos2d_JNI_OnLoad
  - ELF_HOOK_il2cpp_init
  - ELF_HOOK_il2cpp_runtime_invoke
  - ELF_HOOK_unity_fileaccessor_read
  - ELF_HOOK_unity_fileaccessor_read_before2020
- AnoSDK*: 12
  - AnoSDKDelReportData3
  - AnoSDKDelReportData4
  - AnoSDKGetReportData
  - AnoSDKGetReportData2
  - AnoSDKGetReportData3
  - AnoSDKInit
  - AnoSDKIoctl
  - AnoSDKOnPause
  - AnoSDKOnRecvSignature
  - AnoSDKOnResume
  - AnoSDKSetUserInfo
  - AnoSDKSetUserInfoWithLicense

## Anomalies

- sections not covered by any LOAD: ['.shstrtab']
- .text entropy: 3.6 ; .text@entry entropy: 6.69 ; tail-of-image entropy: 0
- section header table at 0xaf843f0 (24 x 64), file size 0xaf849f0
