# NOTICE

StreamedMP for MediaPortal 1.39 is an unofficial community port.

## Original project

- Name: StreamedMP (1920x1080 skin, MediaPortal port of the XBMC MediaStream design)
- Version used as the base: upstream `damienhaynes/streamedmp` master, last commit
  2026-05-17; last upstream release 3.2.2.0 (26 January 2020)
- Authors: Damien Haynes (ltfearme) and the StreamedMP team
- Repository: https://github.com/damienhaynes/streamedmp
- Forum: https://forum.team-mediaportal.com/forums/streamedmp.301/
- License: the upstream repository has no license file. No license is claimed
  here; all rights in the design, artwork and XML remain with the StreamedMP
  authors. This repository carries only the changes needed for MediaPortal 1.39
  and the packaging metadata.

## Changes made for this port

1. Undefined font names remapped to the mediastream family (`font10` ->
   `mediastream10`, `font11` -> `mediastream11`, `font13` -> `mediastream13`,
   `font16` -> `mediastream16c`).
2. Missing core textures mapped to StreamedMP's own artwork (scroll arrows,
   DialogFile, shutdown buttons, OSD visualisation).
3. `now_playing_progress_left/mid/right.png` added from the MediaPortal 1.39
   Titan skin; `FanartHandlerConfig/.../default2.jpg` scaled from 2219x1277 to
   1920x1105.
4. The bundled plugin DLLs (Moving Pictures/Corenerstone/Micropolis, MP-TVSeries,
   Trakt, GlobalSearch, InfoService, FanartHandler, LatestMediaHandler,
   StreamedMPEditor) and the dependency DLLs (TraktAPI, LyricsEngine, NLog,
   Newtonsoft.Json, GoogleTranslateAPI, Interop.SHDocVw, mshtml, TranslateProvider,
   SMPCheckSum) are not redistributed.
5. Packaging metadata created for MediaPortal 1.39 (extension id, English
   description, sections modelled on the standard MPEI installer flow).

## Third-party rights

- MediaPortal is a trademark of its respective owners. This port is not
  affiliated with or endorsed by the MediaPortal team.
- StreamedMP contains plugin views for Moving Pictures, MP-TVSeries, Trakt,
  Argus, My Films, HTPCInfo and others; those plugin names and skins remain the
  property of their respective authors.
