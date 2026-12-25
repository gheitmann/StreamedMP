# -*- coding: utf-8 -*-
"""Builds the MediaPortalExtension.xml for the StreamedMP 3.2.7 (MP 1.39) port."""
from __future__ import annotations

import os
import uuid
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIN = os.path.join(ROOT, "tree", "skin", "StreamedMP")
FONTS = os.path.join(ROOT, "tree", "dest", "Fonts")
SECTIONS = os.path.join(ROOT, "packaging", "sections.xml")
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("7b3e9a14-5c21-4f8e-9a6d-1e4f7c2d8b90")
SKIN_DEST = r"%Skin%\StreamedMP"
VERSION = (3, 2, 9, 0)


def relpath(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def version(parent: ET.Element, major: int, minor: int, build: int, revision: int) -> ET.Element:
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


def dependency(items: ET.Element, kind: str, minimum, maximum, warn_only: bool, message: str) -> None:
    item = ET.SubElement(items, "DependencyItem")
    ET.SubElement(item, "Type").text = kind
    ET.SubElement(item, "Id")
    version(ET.SubElement(item, "MinVersion"), *minimum)
    version(ET.SubElement(item, "MaxVersion"), *maximum)
    ET.SubElement(item, "WarnOnly").text = "true" if warn_only else "false"
    ET.SubElement(item, "Message").text = message
    ET.SubElement(item, "Name").text = kind
    ET.SubElement(item, "Condition").text = "None"


def main() -> None:
    files = []
    for dirpath, _, names in os.walk(SKIN):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            files.append((relpath(full), SKIN_DEST + "\\" + os.path.relpath(full, SKIN)))
    for name in sorted(os.listdir(FONTS)):
        if name.lower().endswith(".ttf"):
            files.append((relpath(os.path.join(FONTS, name)), "%Fonts%\\" + name))
    files.sort(key=lambda f: f[1].lower())

    root = ET.Element("PackageClass")
    ET.SubElement(root, "Version").text = "2.0"

    deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
    message = ("StreamedMP 3.2.9 targets MediaPortal 1.39. Other MP1 releases are unverified; "
               "continue only if the skin engine is available.")
    dependency(deps, "MediaPortal", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Installer", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Skin", (1, 4, 0, 0), (1, 4, 0, 0), False, "Requires MP skin engine 1.4.0.0.")

    sections = ET.parse(SECTIONS).getroot()
    root.append(sections)

    general = ET.SubElement(root, "GeneralInfo")
    ET.SubElement(general, "Name").text = "StreamedMP 3.2.9 (MP 1.39)"
    ET.SubElement(general, "Id").text = str(NS)
    ET.SubElement(general, "Author").text = "Damien Haynes (ltfearme) and the StreamedMP team; 1.39 port by gheitmann"
    ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/StreamedMP"
    ET.SubElement(general, "ForumPage").text = "https://forum.team-mediaportal.com/forums/streamedmp.301/"
    ET.SubElement(general, "UpdateUrl")
    version(ET.SubElement(general, "Version"), *VERSION)
    ET.SubElement(general, "ExtensionDescription").text = (
        "StreamedMP - a 1920x1080 skin ported from the XBMC MediaStream design, with fanart home "
        "layouts, animated weather and plugin views. Unofficial MediaPortal 1.39 port (x86 and x64).")
    ET.SubElement(general, "VersionDescription").text = (
        "3.2.9: myextensions2.xml carries the invisible MPEIPlugin compatibility stub controls (10 Show Only Stable, 11 Show Only Compatible). 3.2.8: myprograms.xml adapted to the 1.39 MyPrograms layout contract: the layout and views menu buttons are menubuttons (controls 2 and 5), refresh is control 4 and the window carries the invisible sort button stub (control 3). "
        "3.2.7: myEmulators.xml gains the invisible MyEmulators compatibility stub control 9 (headerText) the plugin layout defines. "
        "3.2.6: TVSeries.xml gains the MP-TVSeries compatibility stub control 526 (loadingImage) the plugin layout defines. "
        "3.2.5: RadioTime.xml gains the Fast Presets button (control 11) the RadioTime plugin layout defines. "
        "3.2.4: plugin layouts and media that plugin packages used to install under %Skin%\\StreamedMP "
        "are now part of the skin package (389 files added); movingpictures.xml received the plugin compatibility "
        "stub controls. "
        "3.2.3: MediaPortal 1.39 port of the current upstream master (last commit 2026-05-17). "
        "Four font names the skin referenced but never defined (font10, font11, font13, font16) "
        "mapped to the mediastream font family. Missing core textures now use StreamedMP's own "
        "artwork: scroll arrows (arrow_round_*), DialogFile background/buttons/progress and the "
        "shutdown buttons. now_playing_progress_left/mid/right added from MediaPortal 1.39, one "
        "oversized fanart (2219x1277) scaled to 1920. The old bundled plugin DLLs (Moving Pictures, "
        "MP-TVSeries, Trakt, GlobalSearch, InfoService, FanartHandler, LatestMediaHandler) and the "
        "dependency DLLs are not shipped - install the 1.39 plugin versions separately. "
        "3.2.2.0: last upstream release 2020-01-26.")
    ET.SubElement(general, "DevelopmentStatus").text = "Stable"
    ET.SubElement(general, "OnlineLocation")
    ET.SubElement(general, "ReleaseDate").text = "2026-12-25T00:00:00"
    ET.SubElement(general, "Tags").text = "skin,streamedmp,1920x1080,fanart"
    ET.SubElement(general, "Location")
    ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

    params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
    for name, value, kind in (("Icon", "", "File"),
                              ("Online Icon", "", "String"),
                              ("Configuration file", "", "Template"),
                              ("Online Screenshots", "", "String"),
                              ("Force to uninstall on update", "no", "Bool")):
        param = ET.SubElement(params, "SectionParam", Name=name)
        ET.SubElement(param, "Value").text = value
        ET.SubElement(param, "ValueType").text = kind

    items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
    for group_name, description, prefix in (
            ("Skin files", "Skin, media, languages, logos and weather assets", SKIN_DEST),
            ("Fonts", "mediastream fonts for %Fonts%", r"%Fonts%")):
        group = ET.SubElement(items, "GroupItem", Name=group_name)
        ET.SubElement(group, "DisplayName").text = group_name
        ET.SubElement(group, "DefaulChecked").text = "true"
        ET.SubElement(group, "Description").text = description
        file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
        for local, destination in files:
            if not destination.startswith(prefix):
                continue
            name = os.path.basename(local)
            item = ET.SubElement(file_items, "FileItem",
                                 InstallType="CopyFile", SystemFile="false", Modified="true")
            ET.SubElement(item, "Param1")
            ET.SubElement(item, "UpdateOption").text = (
                "NeverOverwrite" if name.lower() in ("skinsettings.xml", "streamedmp.settings.xml")
                else "AlwaysOverwrite")
            ET.SubElement(item, "LocalFileName").text = local
            uid = uuid.uuid5(NS, local)
            ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, name)
            ET.SubElement(item, "DestinationFilename").text = destination

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
    print("%d payload entries -> %s" % (len(files), OUT))


if __name__ == "__main__":
    main()
