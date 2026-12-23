# Ren'Py Gallery Patch Template / Ren'Py 画廊补丁模板

给 Ren'Py 游戏加一个场景画廊的通用补丁模板：主菜单入口、场景格子、翻页、左键点格子直接进场景重播、解锁全部 / 重新上锁无损切换。一个文件搞定，不改原游戏任何文件。

A generic Ren'Py scene-gallery patch template: main-menu entry, scene grid, paging, click a cell to replay the scene, and lossless unlock-all / re-lock. One file, no changes to the original game files.

## 用法 / Usage

1. 把 `zzz_gallery_patch.rpy` 放进游戏的 `game/` 目录（文件名以 `zzz_` 开头，保证最后加载）。
2. 打开文件，把 `GALLERY_SCENES` 换成你游戏的场景清单：`(显示标题, 场景标签, 缩略图路径)`。
3. 如果你游戏判断解锁的办法不是 Ren'Py 自带的 `renpy.seen_label`，改 `gallery_is_unlocked()`。
4. 启动游戏，主菜单右上角有「场景画廊」入口；入口位置不合意就改 `gallery_patch_entry` 的坐标，或把按钮直接加进你游戏的主菜单 screen。

1. Drop `zzz_gallery_patch.rpy` into the game's `game/` folder.
2. Replace `GALLERY_SCENES` with your game's scenes: `(title, label, thumbnail path)`.
3. Adjust `gallery_is_unlocked()` if your game tracks unlocks differently from `renpy.seen_label`.
4. Launch the game and use the gallery entry at the top-right of the main menu.

## 无损解锁 / Lossless unlock

点「解锁全部」前先快照原始解锁状态；点「重新上锁」或离开画廊时恢复，正常游玩解锁的进度不会被误清。两个按钮并排显示、颜色区分（绿=解锁，红=上锁）。

Unlock-all snapshots the original unlock state first; re-locking or leaving the gallery restores it, so progress earned by playing is never wiped. The two buttons sit side by side, colour-coded.

## 注意 / Notes

- 格子数固定 3 列 x 2 行，不满一页自动补空位；改每页数量时同步改 `grid` 的列行数。
- 缩略图路径写相对 `game/` 的路径；图片不存在时 Ren'Py 会报错，先确认路径对。
- 场景重播里如需「结束播放」按钮和 Ctrl/Tab 快进，在你游戏的场景标签里处理，本模板只负责画廊本身。

- The grid is 3x2; if you change scenes per page, update the `grid` dimensions to match.
- Thumbnail paths are relative to `game/`; missing images will error, so check paths first.

## 作者 / Author

Geek Mod Creation Studio — 做 Ren'Py 游戏中文翻译模组。Patreon: https://www.patreon.com/linrui110
