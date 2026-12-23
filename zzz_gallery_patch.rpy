# -*- coding: utf-8 -*-
# Ren'Py 画廊补丁模板（通用版）
#
# 用法：把本文件放进游戏的 game/ 目录（文件名以 zzz_ 开头，保证最后加载，
# 不覆盖原游戏任何文件）。按下面 TODO 把示例场景换成你游戏的场景标签，
# 缩略图换成你自己的图片路径。主菜单会出现「场景画廊」入口。
#
# 无损解锁：点「解锁全部」前先快照原始解锁状态；点「重新上锁」或离开
# 画廊时恢复快照，正常游玩解锁的进度不会被误清。

init python:
    # TODO: 换成你游戏的场景清单：(显示标题, 场景标签, 缩略图路径)
    GALLERY_SCENES = [
        ("示例场景一", "example_scene_1", "images/gallery/thumb_1.jpg"),
        ("示例场景二", "example_scene_2", "images/gallery/thumb_2.jpg"),
        ("示例场景三", "example_scene_3", "images/gallery/thumb_3.jpg"),
    ]
    GALLERY_PER_PAGE = 6  # 每页格子数（3 列 x 2 行）

    _gallery_snapshot = None

    def gallery_is_unlocked(label):
        # TODO: 换成你游戏判断场景是否解锁的办法。
        # 默认用 Ren'Py 自带的 seen_label：玩家看过这个标签就算解锁。
        return renpy.seen_label(label)

    def gallery_unlock_all():
        global _gallery_snapshot
        if _gallery_snapshot is None:
            _gallery_snapshot = {label: gallery_is_unlocked(label)
                                 for _, label, _ in GALLERY_SCENES}
        store._gallery_temp_unlocked = True

    def gallery_relock():
        global _gallery_snapshot
        store._gallery_temp_unlocked = False
        _gallery_snapshot = None

    def gallery_can_play(label):
        return getattr(store, "_gallery_temp_unlocked", False) or gallery_is_unlocked(label)

default _gallery_temp_unlocked = False
default _gallery_page = 0

screen gallery_patch():
    tag menu
    add Solid("#14161c")

    $ total_pages = max(1, (len(GALLERY_SCENES) + GALLERY_PER_PAGE - 1) // GALLERY_PER_PAGE)
    $ page = min(_gallery_page, total_pages - 1)
    $ scenes = GALLERY_SCENES[page * GALLERY_PER_PAGE:(page + 1) * GALLERY_PER_PAGE]

    vbox:
        xalign 0.5
        yalign 0.5
        spacing 18

        text "场景画廊" size 40 xalign 0.5

        grid 3 2:
            spacing 16
            xalign 0.5
            for title, label, thumb in scenes:
                vbox:
                    spacing 6
                    if gallery_can_play(label):
                        imagebutton:
                            idle Transform(thumb, size=(360, 203))
                            hover Transform(thumb, size=(360, 203), matrixcolor=BrightnessMatrix(0.12))
                            action [Hide("gallery_patch"), Call(label)]
                        text title size 20 xalign 0.5
                    else:
                        # 未解锁：压暗缩略图，不可点
                        add Transform(thumb, size=(360, 203), matrixcolor=BrightnessMatrix(-0.55))
                        text "未解锁" size 20 xalign 0.5 color "#888888"
            # 不满一页时补空位，保证 grid 格子数对齐
            for _ in range(GALLERY_PER_PAGE - len(scenes)):
                null width 360 height 235

        hbox:
            xalign 0.5
            spacing 24
            textbutton "上一页" action SetVariable("_gallery_page", max(0, page - 1)) sensitive (page > 0)
            text "[page + 1] / [total_pages]" size 22
            textbutton "下一页" action SetVariable("_gallery_page", min(total_pages - 1, page + 1)) sensitive (page < total_pages - 1)

        hbox:
            xalign 0.5
            spacing 24
            # 解锁全部 / 重新上锁并排，颜色区分
            textbutton "解锁全部" action Function(gallery_unlock_all) text_color "#7dd87d"
            textbutton "重新上锁" action Function(gallery_relock) text_color "#e08a8a"
            textbutton "返回" action [Function(gallery_relock), Return()]

# 主菜单入口：给原主菜单加一个按钮（不改原文件，用 overlay 方式注入）
# 如果你的游戏主菜单 screen 名字不是 navigation，把下面换成对应名字，
# 或直接在主菜单里加一行：textbutton "场景画廊" action ShowMenu("gallery_patch")
screen gallery_patch_entry():
    zorder 90
    textbutton "场景画廊":
        xalign 0.98
        yalign 0.02
        action ShowMenu("gallery_patch")

init python:
    if "gallery_patch_entry" not in config.overlay_screens:
        config.overlay_screens.append("gallery_patch_entry")
