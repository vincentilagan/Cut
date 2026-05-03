bl_info = {
    "name": "XCut",
    "author": "Vincent Ilagan",
    "version": (1, 0, 0),
    "blender": (4, 2, 0),
    "location": "Outliner, Dopesheet, Graph Editor, NLA, VSE, View3D (Object Mode)",
    "description": "Cut (Ctrl+X) for the Outliner and animation editors — finally",
    "category": "Object",
}

import bpy
from . import operators

_addon_keymaps = []

_KEYMAP_DEFS = [
    # (keymap_name, space_type, operator_id, key)
    ("Outliner",     "OUTLINER",         "outliner.xcut_cut",   "X"),
    ("Outliner",     "OUTLINER",         "outliner.xcut_paste", "V"),
    ("Dopesheet",    "DOPESHEET_EDITOR", "xcut.animation_cut",  "X"),
    ("Graph Editor", "GRAPH_EDITOR",     "xcut.animation_cut",  "X"),
    ("NLA Editor",   "NLA_EDITOR",       "xcut.animation_cut",  "X"),
    ("Sequencer",    "SEQUENCE_EDITOR",  "xcut.animation_cut",  "X"),
    ("Object Mode",  "EMPTY",            "xcut.animation_cut",  "X"),
]


def _register_keymaps():
    wm = bpy.context.window_manager
    kc = wm.keyconfigs.addon
    if not kc:
        return

    for km_name, space_type, op_id, key in _KEYMAP_DEFS:
        km = kc.keymaps.new(name=km_name, space_type=space_type)

        # Windows / Linux
        kmi = km.keymap_items.new(op_id, type=key, value='PRESS', ctrl=True)
        _addon_keymaps.append((km, kmi))

        # macOS
        kmi_mac = km.keymap_items.new(op_id, type=key, value='PRESS', oskey=True)
        _addon_keymaps.append((km, kmi_mac))


def _unregister_keymaps():
    for km, kmi in _addon_keymaps:
        km.keymap_items.remove(kmi)
    _addon_keymaps.clear()


def _draw_outliner_menu(self, context):
    layout = self.layout
    layout.separator()
    layout.operator("outliner.xcut_cut", icon='COPYDOWN')
    layout.operator("outliner.xcut_paste", icon='PASTEDOWN')


def register():
    for cls in operators.classes:
        bpy.utils.register_class(cls)

    bpy.types.OUTLINER_MT_object.append(_draw_outliner_menu)
    bpy.types.OUTLINER_MT_collection.append(_draw_outliner_menu)

    _register_keymaps()


def unregister():
    _unregister_keymaps()

    bpy.types.OUTLINER_MT_object.remove(_draw_outliner_menu)
    bpy.types.OUTLINER_MT_collection.remove(_draw_outliner_menu)

    for cls in reversed(operators.classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
