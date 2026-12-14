# StreamedMP — port worksheet (MediaPortal 1.39)

Phase 1 (intake) and phase 2 (analysis) are complete. No skin file has been changed yet.

## 1. Source

| | |
|---|---|
| Upstream | **GitHub `damienhaynes/streamedmp`** (author ltfearme), master, last commit 2026-05-17 |
| Releases | 3.2.2.0 (2020-01-26), 3.2.1.0 (2017-11-04) — release assets are 150 MB Windows EXE installers (InstallShield), which refuse to install on MP x64 (forum thread 141175) |
| Repository entry | StreamedMP 3.2.1.0, 4 Nov 2017 — older than master, **no download link in the repository** |
| Coordinate space | `references.xml`: width **1920**, height **1080**, version 1.4.0.0 -> already 1080p, do not scale |
| Forum | "StreamedMP MP x64 support" (thread 141175, Mar 2024, last post Oct 2025): users report the EXE refuses to install on x64; manual copy works but the **mediastream font is missing** (the EXE installs `StreamedFonts` to `%Fonts%`) |

## 2. What the repository contains (measured on master)

5,479 files / 564 MB; skin-relevant part staged: **5,115 files / 264 MB**.

| Folder | Files | Size | Take? |
|---|---|---|---|
| root `*.xml` (skin windows) | 507 | | yes -> `%Skin%\StreamedMP` |
| Media | 2,018 | 152 MB | yes |
| TVLogos | 1,407 | 19 MB | yes |
| AnimatedWeather | 618 | 11 MB | yes |
| Language | 262 | 2 MB | yes |
| DefaultSkins\Trakt\DefaultWide | 111 | <1 MB | yes (Trakt fallback skins) |
| WeatherBackgrounds | 48 | 13 MB | yes |
| FanartHandlerConfig | 45 | 12.5 MB | yes (contains the one oversized image, see 4) |
| NowPlayingScreens | 36 | 1.4 MB | yes |
| SplashScreens | 34 | 43.5 MB | yes |
| Sounds / RecentlyAdded / ClearArt | 22 | 1 MB | yes |
| StreamedFonts | 3 ttf | | yes -> `%Fonts%` (Default.ttf, DefaultCaps.ttf, TitleCaps.ttf) |
| StandardHomeAeonMod, WorldWeatherConfig | 5 | | yes |
| **Applications** | 187 | 12.6 MB | **no** - C# sources of StreamedMPConfig/Editor/SMPCheckSum/Patch (tools) |
| **Plugins** | 24 | 14.5 MB | **no** - 23 old plugin DLLs, see 3 |
| **PluginDependencies** | 11 | 9.2 MB | **no** - DLLs for those old plugins (TraktAPI, LyricsEngine, ...) |
| **MSI** | 32 | 3.1 MB | **no** - InstallShield project (Setup.Rul) |
| SkinUpdate, GFX Source Files, Transifex, Trevor-checksum, .git | 89 | | **no** - changelogs, .pdn sources, tooling |

## 3. Dependencies — the real complexity

The package ships its **own, outdated copies** of every plugin it works with:

| Bundled in `Plugins/windows` + `process` | Current 1.39 situation |
|---|---|
| `Micropolis.*` + `Cornerstone*.dll` = **Moving Pictures** (old) | Moving Pictures 1.8.4.1 (2020); not ported here |
| `MP-TVSeries.dll` (old) | MP-TVSeries 4.3.6.0 (2020); not ported here |
| `GUIGlobalSearch.dll` (old) | Global Search 2.0.0.74 (2014) |
| `InfoService.dll` (old) | InfoService 1.8.5 — **compiles** against 1.39, runtime test open |
| `FanartHandler.dll` (old) | **ported** (4.0.5.999) |
| `LatestMediaHandler.dll` (old) | **ported** (2.5.0.2026) |
| `StreamedMPEditor.dll` (process) | x86-era helper, not shipped here |
| Trakt plugin (in `PluginDependencies`: TraktAPI.dll) | Trakt 6.0.3.0 (2020) |

Plus skin windows for plugins that are blocked or gone: My Films, Argus (TV), Media Slayer,
My Emulators 2, myRSS, HTPCInfo, ShowTimes, OnlineVideos, MyLyrics, Clickfinder ...

Decision (same as Xtreme): **ship the skin only**, no plugin DLLs, no dependency DLLs. The
user installs the 1.39 plugin versions separately (FanartHandler, LatestMediaHandler,
OnlineVideos, HTPCInfo, MyLyrics, ShowTimes, SubCentral, InfoService are available or ported).
Document in README which plugin supplies which windows.

## 4. Audit against the 1.39 reference

| Metric | Value |
|---|---|
| XML files | 864 |
| Images | 4,219 |
| Images above 1920 px | **1** — `FanartHandlerConfig\Skin Fanart\UserDef\tv\default2.jpg` (2219x1277) |
| Palette PNGs | 313 (no upscale pass needed: already 1080p) |
| Distinct window IDs | 742 |
| Parse errors | 0 |
| Unknown font names | 4 real + 2 skin properties (`#labelFont`, `#selectedFont`) |
| Missing includes | 7 (all `Trakt.*`) |
| Unresolved texture names | 40 unique (55 uses) |

### 4.1 Fonts (4 names)

`fonts.xml` defines 19 fonts, all `mediastream*` (mediastream9c ... mediastream28tc) plus
`font12/font14/font18`. Referenced but undefined: `font10`, `font11`, `font13`, `font16`:

| Name | Files |
|---|---|
| `font10` | Argus_RecordedRadio2.xml, DefaultSkins\Trakt\DefaultWide\Trakt.AccountDialog.xml, ... |
| `font11` | DefaultSkins\Trakt\DefaultWide\Trakt.Calendar.xml, Trakt.Common.Properties.Episodes/Movies.xml |
| `font13` | DefaultSkins\Trakt\...\Trakt.RecentShouts.xml, Trakt.Shouts.xml, musicFullScreen.xml |
| `font16` | DefaultSkins\Trakt\...\Trakt.AccountDialog.xml, musictrivia.xml, myextensions2slideshow.xml |

Mapping proposal: font10->mediastream10, font11->mediastream11, font13->mediastream13 (does not
exist -> mediastream12 or mediastream14c), font16->mediastream16c (or mediastream14c). Needs a
look at each line before deciding.

### 4.2 Missing includes (7, all Trakt)

`Trakt.Common.Properties.Episodes/Users/Movies/Shows.xml`, `Trakt.Common.Facade.xml`,
`Trakt.Common.Facade.Episodes.xml`, `Trakt.AccountDialog.xml` - all present inside
`DefaultSkins\Trakt\DefaultWide\`. The Trakt plugin resolves its skin from
`DefaultSkins\Trakt\DefaultWide` as fallback, so this is expected behaviour and **works at
runtime** (DefaultWideHD 1.39 has the same files at root instead). Verify in the client log.

### 4.3 Missing textures (40 names) - three classes

1. **Regardless of plugin, visible in core windows** and fixable from StreamedMP's own artwork:
   - `references.xml` scrollbar arrows: `page_up_focus/nofocus.png`, `page_down_focus/nofocus.png`
     -> StreamedMP has `arrow_round_up_focus/nofocus.png`, `arrow_round_down_focus/nofocus.png`.
   - `DialogFile.xml`: `dialog_background.png`, `small_button_focus/nofocus.png`,
     `osd_progress_background.png` -> StreamedMP has own dialog graphics (`dialoginfobg.png`,
     `dialogprogressbg.png`, `osdprogressback.png`, `dialogbigbuttonfo/nf.png`).
   - `references.xml`: `menu_list_nofocus.png`, `mouse_left_vertical.png`, `mouse_right_vertical.png`.
2. **Plugin windows** (Trakt DefaultWide skins, Argus, MediaSlayer, myprograms, myrss,
   MusicMenu lastFM/my music shares, rockstar) -> carried, documented, not invented.
3. **Available in Titan 1.39** (10 names: `calibration_bar`, `dialog_background`,
   `now_playing_progress_left/mid/right`, `osd_progress_background_medium`, `page_up/down_*`):
   candidates to copy when class 1 mapping is not preferred.

### 4.4 Oversized image

`FanartHandlerConfig\Skin Fanart\UserDef\tv\default2.jpg` is 2219x1277 - scale to 1920x1105.

## 5. Work list

| # | Task | Size |
|---|---|---|
| 1 | Map the 4 undefined fonts to StreamedMP fonts (check each line) | S |
| 2 | Replace missing core textures with StreamedMP's own equivalents (references.xml arrows, DialogFile) or copy the Titan 1.39 ones | S-M |
| 3 | Downscale `default2.jpg` to 1920 width | S |
| 4 | Verify Trakt fallback imports at runtime | S |
| 5 | Exclude `Plugins/`, `PluginDependencies/`, `Applications/`, `MSI/`, tooling from the package | S |
| 6 | Build MPEI: skin -> `%Skin%\StreamedMP`, fonts -> `%Fonts%`, sections from the original installer layout | M |
| 7 | x86 + x64 runtime test, screenshots, log check | M |
| 8 | English README/NOTICE, release, list/wiki update, forum post | S |
| 9 | Document the plugin dependency matrix in the README | S |

## 6. Effort

**M, 1.5-2 days.** The skin itself is in good shape (0 parse errors, 1080p, structured repo),
the work is texture/font hygiene plus the plugin-dependency documentation, and the MPEI
build without the legacy plugin bundle.
