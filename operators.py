import bpy

_cut_clipboard = []


def _find_parent_collection(target, search_root):
    if isinstance(target, bpy.types.Object):
        if target.name in search_root.objects:
            return search_root
        for child in search_root.children:
            result = _find_parent_collection(target, child)
            if result:
                return result
    elif isinstance(target, bpy.types.Collection):
        if target.name in [c.name for c in search_root.children]:
            return search_root
        for child in search_root.children:
            result = _find_parent_collection(target, child)
            if result:
                return result
    return None


def _is_ancestor(col, potential_descendant):
    if col == potential_descendant:
        return True
    for child in col.children:
        if _is_ancestor(child, potential_descendant):
            return True
    return False


class OUTLINER_OT_xcut_cut(bpy.types.Operator):
    bl_idname = "outliner.xcut_cut"
    bl_label = "Cut"
    bl_description = "Cut selected objects or collections to move them to another collection"
    bl_options = {'REGISTER'}

    def execute(self, context):
        global _cut_clipboard

        selected = [
            id for id in context.selected_ids
            if isinstance(id, (bpy.types.Object, bpy.types.Collection))
        ]

        if not selected:
            self.report({'WARNING'}, "Nothing to cut — select objects or collections in the Outliner")
            return {'CANCELLED'}

        _cut_clipboard = selected
        names = ", ".join(id.name for id in selected)
        context.workspace.status_text_set(
            f"XCut: {len(selected)} item(s) ready to paste  [Ctrl+V / Cmd+V]"
        )
        self.report({'INFO'}, f"Cut: {names}")
        return {'FINISHED'}


class OUTLINER_OT_xcut_paste(bpy.types.Operator):
    bl_idname = "outliner.xcut_paste"
    bl_label = "Paste (Move Here)"
    bl_description = "Move cut items into the active collection"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        global _cut_clipboard

        if not _cut_clipboard:
            return {'PASS_THROUGH'}

        target = context.collection
        if target is None:
            self.report({'WARNING'}, "Click a collection in the Outliner first")
            return {'CANCELLED'}

        scene = context.scene
        moved = []
        skipped = []

        for item in _cut_clipboard:
            if isinstance(item, bpy.types.Collection):
                if item == target or _is_ancestor(item, target):
                    skipped.append(item.name)
                    continue

            parent = _find_parent_collection(item, scene.collection)
            if parent is None:
                skipped.append(item.name)
                continue

            if parent == target:
                moved.append(item.name)
                continue

            if isinstance(item, bpy.types.Object):
                parent.objects.unlink(item)
                target.objects.link(item)
            elif isinstance(item, bpy.types.Collection):
                parent.children.unlink(item)
                target.children.link(item)

            moved.append(item.name)

        _cut_clipboard = []
        context.workspace.status_text_set(None)

        if skipped:
            self.report(
                {'WARNING'},
                f"Moved {len(moved)}, skipped {len(skipped)} (circular reference or item not found)"
            )
        else:
            self.report({'INFO'}, f"Moved {len(moved)} item(s) into '{target.name}'")

        return {'FINISHED'}


class XCUT_OT_animation_cut(bpy.types.Operator):
    bl_idname = "xcut.animation_cut"
    bl_label = "Cut"
    bl_description = "Cut selected items (copy + delete) — paste with Ctrl+V"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        if context.area is None:
            return False
        area = context.area.type
        if area in {'DOPESHEET_EDITOR', 'GRAPH_EDITOR', 'NLA_EDITOR', 'SEQUENCE_EDITOR'}:
            return True
        if area == 'VIEW_3D' and context.mode == 'OBJECT':
            return True
        return False

    def execute(self, context):
        area = context.area.type

        if area == 'DOPESHEET_EDITOR':
            bpy.ops.action.copy()
            bpy.ops.action.delete()

        elif area == 'GRAPH_EDITOR':
            bpy.ops.graph.copy()
            bpy.ops.graph.delete()

        elif area == 'NLA_EDITOR':
            try:
                bpy.ops.nla.copy()
            except Exception:
                pass
            bpy.ops.nla.delete()

        elif area == 'SEQUENCE_EDITOR':
            bpy.ops.sequencer.copy()
            bpy.ops.sequencer.delete()

        elif area == 'VIEW_3D' and context.mode == 'OBJECT':
            bpy.ops.view3d.copybuffer()
            bpy.ops.object.delete()

        self.report({'INFO'}, "Cut — paste with Ctrl+V")
        return {'FINISHED'}


classes = (
    OUTLINER_OT_xcut_cut,
    OUTLINER_OT_xcut_paste,
    XCUT_OT_animation_cut,
)
