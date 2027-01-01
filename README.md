# StreamedMP for MediaPortal 1.39

## Original project

- Original repository: https://github.com/damienhaynes/streamedmp
- Original author(s): Damien Haynes (ltfearme) and the StreamedMP team
- Licence: No licence file in the upstream repository; no licence is claimed. All rights remain with the authors.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Unofficial port of the **StreamedMP** skin (upstream `damienhaynes/streamedmp`
master, next after release 3.2.2.0 of January 2020) to MediaPortal 1.39, x86 and
x64.

StreamedMP is the MediaPortal port of the XBMC *MediaStream* design: 1920x1080,
fanart home layouts, animated weather, channel logos and views for the popular
MediaPortal plugins.

## Status

| Item | Value |
|---|---|
| Version | 3.2.19 (port of the upstream master, last commit 2026-05-17) |
| Package | `StreamedMP-3.2.19-MP139.mpe1`, 263,958,004 bytes, 5,515 files |
| Resolution | 1920x1080 layout (`references.xml`), 4,222 images, none above 1920 px |
| Architecture | AnyCPU (skin only - no plugin DLLs) |
| Verified in | MediaPortal 1.39 x86 and x64 (`Skin is StreamedMP using theme Skin default`) |

## What the port changes

- **Fonts:** `font10`, `font11`, `font13`, `font16` were referenced by the skin
  (Trakt fallback skins, `musicFullScreen.xml`, `musictrivia.xml`,
  `myextensions2slideshow.xml`, `Argus_RecordedRadio2.xml`) but never defined.
  They now point at the mediastream family: `mediastream10`, `mediastream11`,
  `mediastream13`, `mediastream16c`.
- **Core textures** now use StreamedMP's own artwork instead of missing files:
  scroll arrows in `references.xml` (`page_up/down_*` -> `arrow_round_up/down_*`),
  `DialogFile.xml` (`dialog_background` -> `dialoginfobg`, progress background ->
  `osdprogressback`, buttons -> `dialogbigbuttonfo/nf`), the shutdown buttons in
  `DialogMenuBottomRight.xml`, and `osdviznf no_focus.png` -> `osdviznf.png`.
- `now_playing_progress_left/mid/right.png` added from MediaPortal 1.39;
  one oversized fanart (`FanartHandlerConfig/.../tv/default2.jpg`, 2219x1277)
  scaled to 1920x1105.
- **No plugin DLLs and no dependency DLLs.** The upstream installer bundle
  (Moving Pictures, MP-TVSeries, Trakt, GlobalSearch, InfoService, FanartHandler,
  LatestMediaHandler, Cornerstone, Micropolis, TraktAPI, LyricsEngine, ...) is
  not shipped - those are 2014-2020 builds, x86 or unverified on 1.39. Install
  the current plugin versions separately.
- **Fonts:** `Default.ttf`, `DefaultCaps.ttf`, `TitleCaps.ttf` install to `%Fonts%`
  (required - without them the mediastream font is missing).
- **Plugin layouts and media are skin-owned:** 389 plugin layouts and media files
  that plugin packages used to install under `%Skin%\StreamedMP` are now part of the
  skin package; `movingpictures.xml` received the plugin's invisible compatibility
  stub controls. Plugin packages can drop their StreamedMP copies; 5 plugins still
  log missing control ids from the skin's older layouts (MPEIPlugin, MyFilms,
  MyPrograms, ShowTimes, WorldClock).
- 3.2.9: MPEIPlugin compatibility stub controls added to the Extensions layouts where the skin's older layout lacked the bound control ids (myextensions2.xml 9/10/11, myextensions2settings.xml 3, myextensions2info.xml 9); P4 sweep after standalone install into both portable clients: MPEIPlugin window 801 opens on all 21 complete skins x64 and x86 with 0 missing controls, 0 skin errors.
- **3.2.8:** `myprograms.xml` adapted to the 1.39 MyPrograms layout contract: View-As is a menubutton (control 2), Switch View moves to the views menubutton (control 5), Refresh becomes control 4, and the window carries the invisible sort button stub (control 3). MyPrograms no longer logs missing control ids or button type conversion errors for StreamedMP. P4 sweep after standalone install into both portable clients: MyPrograms window 3 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors.
- **3.2.7:** `myEmulators.xml` carries the invisible MyEmulators compatibility
  stub control 9 (`headerText`) the plugin layout defines; MyEmulators no longer
  logs missing controls.
- **3.2.6:** `TVSeries.xml` carries the MP-TVSeries compatibility stub control
  526 (`loadingImage`) the plugin layout defines; MP-TVSeries no longer logs
  missing controls.
- **3.2.5:** `RadioTime.xml` gains the Fast Presets button (control 11,
  `#RadioTime.Translation.FastPresets.Label`) between Random (10) and Switch
  view (2), taken from the RadioTime plugin's own StreamedMP layout; the
  Search button links up to it. RadioTime no longer logs missing controls.

## Plugin dependencies

The skin ships windows for plugins; without a plugin the window simply never
opens. The skin core (Basic Home, clock, fanart, music, videos, pictures, TV,
settings, dialogs) works **without any plugin** - verified with all third-party
plugins disabled.

| Plugin | 1.39 status | What the skin uses it for |
|---|---|---|
| Fanart Handler | ported (4.0.5.999) | fanart in home and facade views |
| Latest Media Handler | ported (2.5.0.2026) | "latest" row / recently added |
| OnlineVideos | ported | online video views and OSD |
| HTPCInfo | ported | system gauges |
| MyLyrics | ported | lyrics window |
| ShowTimes | ported | cinema view |
| SubCentral | compiles | subtitles dialog |
| InfoService | compiles | RSS / feeds |
| Moving Pictures | not ported | movie views |
| MP-TVSeries | not ported | series views |
| Trakt | not ported | Trakt windows (fallback skins in `DefaultSkins\Trakt\DefaultWide`) |
| Global Search | not ported | global search window |
| My Films, Argus, Media Slayer, myRSS, Emulators 2, WorldWeather | blocked or replaced | their windows are carried unchanged |

Basic Home entries that point at a plugin without the plugin installed are dead
ends; they can be changed with the Basic Home editor.

## Install

MediaPortal Configuration -> Extensions -> **File -> Install package** ->
`StreamedMP-3.2.9-MP139.mpe1`, then select *StreamedMP* in the skin section (and
restart MediaPortal once so the font cache is rebuilt).

## Verification

| Check | Result |
|---|---|
| Static audit against 1.39 | 0 parse errors, 0 images > 1920 px, no undefined fonts, no missing includes outside the Trakt fallback skins |
| x64 client, no third-party plugins | `Main: Skin is StreamedMP`, Basic Home complete, 0 `SKIN: Missing`, 0 `[Error]` |
| x64 client with plugins | same; only the known test-client plugin constructors fail (MyMenu/MySleepTimer/MultiShortcut) |
| x86 client | `Main: Skin is StreamedMP`, Basic Home complete, 0 `SKIN: Missing` |
| Known warnings | `musicOverlay/videoOverlay` missing control ids (skin uses its own overlays), `Texture ... too large to be cached` (textures above the 1024x1024 packer cache limit - rendered normally, just uncached) |
| Plugin window sweep (x64, x86) | 56/56 plugin windows open, 0 skin errors (x64: the same three pre-existing sweep failures); 6 plugins log missing control ids from the skin's older layouts |

Credits: StreamedMP by **Damien Haynes (ltfearme)** and the StreamedMP team;
port, fixes and packaging by gheitmann. MediaPortal is a trademark of its
respective owners; not affiliated with the MediaPortal team.

## ShowTimes layout (3.2.10)

The skin now owns the ShowTimes layout: `tree/skin/StreamedMP/ShowTimesGUI.xml` carries the per-skin layout ShowTimes 1.5.19 shipped, moved into the skin package. The older skin layout lacked the controls the plugin binds (listcontrol 50, headerLabel 51, detailsText 52, statusLabel 53, posterImage 55, fanartImage 56). ShowTimes 1.5.20 no longer ships skin files.

Package 3.2.10 rebuilt with the new layout (same payload file set). P4 sweep after standalone install into both portable clients: ShowTimes window 7111992 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-showtimes-fix-x64.log, logs/sweep-showtimes-fix-x86.log).

## MyFilms layout (3.2.11)

The skin carries the controls the MyFilms plugin binds (MyFilmsGUI.MyFilms [SkinControl] ids): `tree/skin/StreamedMP/MyFilms.xml` now has invisible compatibility stubs for the bound ids the layout lacked (loadingImage 22, logos 2001, 2002, 2003). The stubs are 1x1 at -10,-10, visible no; no design changes. MyFilms 6.1.5.1 no longer ships skin files.

Package 3.2.11 rebuilt with the replaced layout member(s) (tree/skin/StreamedMP/MyFilms.xml); bytes otherwise identical to the previous package. P4 sweep after standalone install into both portable clients: MyFilms window 7986 opens on x64 and x86, 0 missing controls, 0 skin errors; no MyFilms layout or control type errors in MediaPortal.log (logs/sweep-myfilms-final-x64.log, logs/sweep-myfilms-final-x86.log).

## WorldPlaces layout (3.2.12)

WorldPlaces 2.1.22 no longer installs skin files; the skin owns its WorldPlaces layouts. `tree/skin/StreamedMP/WorldPlaces.xml`, `tree/skin/StreamedMP/WorldPlacesOverlay.xml` now carry WorldPlaces 2.1.22 layouts from the plugin repository Skins/StreamedMP: status label id 8, list facade view, map image id 51 (#WorldPlaces.LocationItemMapImage), zoom button id 5 (#WorldPlaces.TranslationZoomMap), overlay #WorldPlaces.OverlayImage/#WorldPlaces.OverlayFooter.

Package 3.2.12 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: WorldPlaces window 7981 opens on all 21 selectable skins x64 and x86, 0 missing controls, 0 skin errors (logs/sweep-wp-fix-x64.log, logs/sweep-wp-fix-x86.log).

## WorldClock layout (3.2.13)

WorldClock 2.0.4 no longer installs skin files; the skin owns its WorldClock layout. `tree/skin/StreamedMP/WorldClock.xml` now carry the invisible compatibility stub controls for the WorldClock plugin's [SkinControl] bindings (4 headerLabel, 5 footerLabel, 6 profileLabel).

Package 3.2.13 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep after tree sync and after standalone install in both portable clients: WorldClock window 7978 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-worldclock-fix-x64.log, -x86.log, logs/sweep-worldclock-final-x64.log, -x86.log).

## MediaPortal 1.39 UI plugin layouts (3.2.14)

PowerControl.xml now carries the PowerControl 1.0.3 layout; they are the plugin projects' existing 1.39 per-skin layouts, the legacy layouts belonged to the discontinued upstream VolumeControl/PowerControl/ScreenControl/BingImage plugins (old window ids 7971/7983/7975/7974); the 1.39 plugin projects generated per-skin layouts for all maintained skins, the same layouts the other skins already carry. 

Package 3.2.14 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep after standalone install in both portable clients: VolumeControl (3362), PowerControl (3361), ScreenControl (3359), BingImage (3356) and MailTip (7970) windows open on the 8 rebuilt skins x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-ui133-x64.log, logs/sweep-ui133-x86.log, logs/sweep-ui133-amped-mailtip-x64.log).

## MyFilms detail layout compatibility (3.2.15)

MyFilms 6.1.5.1 no longer installs skin files; the skin owns its MyFilms layouts. `MyFilmsDetail.xml`, `MyFilmsDialogRating.xml` now carry the invisible MyFilms compatibility stubs the plugin binds ([SkinControl] fields of MyFilmsDetail / MyFilmsDialogSetRating: facadePersons 50, facadeMovieThumbs 51, ImgMovieThumbsDir 1002, dummyFacadeMovieThumbsAvailable 45, BtnMaj/BtnFirst/BtnLast 107/106/105, BtnTraktMenu 110, ImgDetFilm/ImgDetFilm2 2024/2023, ImgID2001/2002/2003/2012, ImgDD 2072, m_SearchAnimation 2080, ImgFanart/ImgFanartDir 1000/1001; rating dialog LblRating 5) and the rating heading (id 2) is a fadelabel like the plugin's own layout. Stubs are 1x1 at -10,-10 with `visible no`; no design changes. 

Package 3.2.15 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: MyFilmsDetail window 7987 and MyFilmsDialogRating window 7988 open on all 21 selectable skins x64 and x86, 0 missing controls, 0 type errors, 0 skin errors (logs/sweep-myfilms-detail-x64.log, logs/sweep-myfilms-detail-x86.log).

## MediaPortal 1.39 plugin layout fixes (3.2.16)

Round-2 plugin layout fixes for MediaPortal 1.39: `SleepControl.xml`, `mvCentral.xml`. Control types in the plugin-owned [SkinControl] layouts match the classes the plugins cast to, missing textures are shipped by the skin, SleepControl (window 3360) and HTPCInfoSummary carry the controls the plugins bind.

Package 3.2.16 rebuilt with the replaced/added payload members; bytes otherwise identical to the previous package. Retested in both portable clients after the round-2 fixes; see mp-tools/final-verification for the per-case evidence.

## MailTip footer buttons (3.2.17)

`MailTip.xml`: the five footer buttons (control ids 2, 3, 4, 5, 9) are wider so "Loeschen/Papierkorb", "Alle loeschen", "Anhaenge speichern" and "Synchronisieren" are no longer clipped.

Package 3.2.17 rebuilt with the replaced layout member; bytes otherwise identical to the previous package.

## MediaPortal 1.39 REVIEW baseline fixes (3.2.18)

MediaPortal 1.39 skin layout fix.

* Add `SkinInfo.xml` (window 7982, MediaPortal.Plugins.mySkinInfo.GUISkinInfo) with the contract controls 0, 1, 2 and 3 (skin info page with Back control). The skin previously had no layout for window 7982, so the plugin window fell back to the missing-skin-file screen.
* Package 3.2.18 rebuilt with the added payload member; all other bytes unchanged.
* Retested in both portable MediaPortal 1.39 clients (x64/x86); the SkinInfo window opens with the skin info page and Escape returns to Basic Home.

## MediaPortal 1.39 REVIEW baseline fixes (3.2.19)

MediaPortal 1.39 skin fixes.

* myalarm.xml / myalarmdetails.xml: use window ids 50900 / 50901 instead of the obsolete 5000 / 5001.
* Package 3.2.19 rebuilt with the replaced/added payload members; all other bytes unchanged.
* Retested in both portable MediaPortal 1.39 clients (x64/x86).
