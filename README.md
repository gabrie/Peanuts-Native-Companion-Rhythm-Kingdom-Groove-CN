# Rhythm Heaven Groove — Peanuts Native Companion (US, English) 1.0.1

- Game: Rhythm Heaven Groove US v0 / 1.0.0, TitleID 0100D9F01D474000, main build 03ff4a3bec96bde3a2e37ce3aa4caa0c (pack.tsv), no update/DLC.
- Companion: official igawa6/eden-duo-companions rhythm-heaven-groove-1.0.0 adapted, English unchanged, no localization yet. Official zip SHA-256 c0d89315f96e5229c0b487d0b1227395da3822186f20c122e2c575e1bcc86da6 (873,685 bytes), no native module (manifest + data json + images only), patches running game code to record press, does not write save.
- Adaptation (transform.py): default canvas 1280x960 (Lite+ 4:3), canvas_alt 1240x1080 when:narrow (Thor 8:7 auto, official layout via rect_alt). All 225 rects scaled SX=1280/1240 SY=960/1080, originals in rect_alt; x_scale=1.032258 y_scale=0.888889 (dynamic timing offsets are canvas pixels). min_runtime 17->25 (canvas_alt needs runtime 25). manifest compact. Version 1.0.1, filename 0100D9F01D474000-RhythmHeavenGroove-1.0.1.dsmod.zip.
- Known limitation: runtime canvas_alt swap only swaps rect/wrap_width, not x_scale/y_scale/text_scale, so on Thor dynamic offsets use Lite+ scale factors (x +3.2%, y -11.1%). Rects themselves are exact official on Thor. Unverified on Thor.
- Host: peanutduo already registered 0100D9F01D474000 (release-titles/games.json/games.tsv/peanuts_games.json/nxGames, kit kits/games/0100D9F01D474000.tsv official 1.0.1, since 0.2.0). PeanutDuo 0.2.3.9 built with bundled kits P5R Asia 01004B10157F2000 + Unicorn HK 010054B01AD92000 (Rhythm kit is official remote, not bundled), profile assets/profiles/0100D9F01D474000.profile.bin present.
- Game pack: scripts/peanuts-build.sh XCI --nup, 35 shaders ok 35/35, android-pack 32.7 MiB, .nup 3.2G.
- Install: companion zip to Download/Companion/, Install from file. Do not rename. Not bundled in APK, installed dir untouched.
- Unverified: real-device launch, lower screen, Install button flip, Thor.

## 1.0.2 汉化 (2026-12-31, localize.py, pushed Lite+ Download/Companion, old 1.0.1 deleted, device SHA-256 read-back matched)

- Package: 0100D9F01D474000-RhythmHeavenGroove-1.0.2.dsmod.zip, 574,330 bytes, SHA-256 38efe6bf6689920d9ba7298401330c25b00f7a5e75b86e5e47dbce6ee80d9453. Name (package.json + manifest): 节奏天国 奇迹之星 判定. Canvas/canvas_alt/rect_alt/min_runtime 25 unchanged from 1.0.1.
- Redrawn images (same size/colors/layout, Noto Sans CJK SC Bold, ink-bbox centered): settings.png （设置/毫秒/判定历史/提示/音符/得分/记录/目标）, help_note.png, help_score.png, help_target.png (full Chinese body text), back.png （返回）, on.png （开）, off.png （关）, target.png （目标 =), times.png (x -> ×). No other image carries text (guide/axis/note_*/gear/dot/ring/star/spark icons only; font.png digits only; slash.png is /). Remaining Latin: ms unit (ms_e/ms_l/ms_p + "45 ms" in help_score) and digits, by design.
- Official terms from ROM Simplified Chinese text (romfs mesg/CN/CNzh vs US/USen, extracted via hactool built from source; extraction deleted after use): game name 节奏天国 奇迹之星 (control.nacp), Score=得分 / High Score=最高得分 (common.msbt), Perfect=完美 (scene_perfect/music_name 完美达成， scene_main_menu 挑战完美）, Back=返回 (common.msbt), Settings=设置 (scene_start_menu 朗读设置）, Guide=提示 (stage_moon/hammer guide=提示）, Record=记录 (stage_blanco/trolley 记录为）, Target=目标 (generic in-game word).
- No official in-game counterpart (Barely / Music Note Perfect / note marks never appear in US text; CN has no 音符/打偏/不中） — companion-only descriptive translations: Barely=打偏， Miss=不中， Music Note Perfect=音符完美， NOTE=音符， goal score=目标分， HISTORY=判定历史， MS=毫秒， ON/OFF=开/关.
- Unverified: real-device Install from file, lower-screen rendering of 1.0.2 (Gabrie to confirm), Thor. Source stays on Ubuntu, not uploaded, pending device pass.

## Final status (2026-12-31)
- Gabrie confirmed on Lite+ that 1.0.2 is OK; compile residuals cleaned (~3.5G), source and ROM retained.
- Thor 8:7 layout is by canvas_alt auto-detection, not yet verified on a Thor device.
- This repository is the complete source: transform.py (1.0.1 adaptation), localize.py (1.0.2 localization), build-game.sh, official 1.0.0 package, and dist 1.0.1/1.0.2 packages. Rebuild byte-identity is not guaranteed.
