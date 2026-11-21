"""Build the approved, isolated Courtyard calibration and graybox.

Run with the existing master loaded and auto-execution disabled:
  Blender --background --disable-autoexec --python-exit-code 1 BlenderStudio/DiamondRush_Oblique.blend \
    --python BlenderStudio/scripts/build_courtyard_graybox.py

Only writes the separate draft and BlenderStudio/renders/AngkorCourtyard.
Use -- --replace-draft deliberately to regenerate this generated draft.
"""

import argparse
from collections import deque
import hashlib
import json
import math
from pathlib import Path
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
MASTER = ROOT / "BlenderStudio/DiamondRush_Oblique.blend"
DRAFT = ROOT / "BlenderStudio/Angkor_Courtyard_Draft.blend"
OUT = ROOT / "BlenderStudio/renders/AngkorCourtyard"
PITCH = math.sqrt(2)
WIDTH, HEIGHT = 20, 14


def layout():
    cells = [["#"] * WIDTH for _ in range(HEIGHT)]

    def room(x0, y0, x1, y1):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                cells[y][x] = "."

    room(1, 1, 5, 3)       # Safe southwest entrance.
    room(4, 4, 5, 6)       # First dig corridor.
    room(4, 5, 8, 6)
    room(7, 5, 12, 8)      # Central courtyard.
    room(1, 7, 4, 10)      # West alcove.
    room(4, 8, 7, 8)
    room(12, 6, 15, 7)
    room(15, 6, 18, 9)     # East alcove.
    room(3, 11, 16, 11)    # Reconnecting upper path.
    room(3, 10, 4, 11)
    room(16, 9, 16, 11)
    room(9, 9, 10, 12)
    cells[5][6] = "#"      # First red is on the only route out of the dig corridor.
    cells[7][4] = "#"      # West alcove is entered from the courtyard/upper loop.
    for x in (4, 5):
        for y in (4, 5):
            cells[y][x] = "d"
    for x, y in ((2, 9), (17, 8)):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            cells[y + dy][x + dx] = "d"
    for x, y in ((6, 6), (2, 9), (17, 8)):
        cells[y][x] = "r"
    cells[2][3] = "P"
    cells[13][9] = cells[13][10] = "E"
    return cells


def validate_layout(cells):
    start = next((x, y) for y, row in enumerate(cells) for x, c in enumerate(row) if c == "P")
    reds = {(x, y) for y, row in enumerate(cells) for x, c in enumerate(row) if c == "r"}
    exits = {(9, 13), (10, 13)}

    def flood(dig, blocked=None):
        seen, queue = {start}, deque([start])
        while queue:
            x, y = queue.popleft()
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                p = nx, ny = x + dx, y + dy
                if not (0 <= nx < WIDTH and 0 <= ny < HEIGHT):
                    continue
                if p == blocked or p in seen or cells[ny][nx] == "#" or (not dig and cells[ny][nx] == "d"):
                    continue
                seen.add(p)
                if cells[ny][nx] != "E":
                    queue.append(p)
        return seen

    opened, closed = flood(True), flood(False)
    walkable = {(x, y) for y, row in enumerate(cells) for x, c in enumerate(row) if c != "#"}
    assert len(reds) == 3 and reds <= opened and exits <= opened
    assert not reds & closed, "All three reds must require digging."
    assert not (reds - {(6, 6)}) & flood(True, blocked=(6, 6)), "Intro red must precede the branches."
    assert walkable <= opened, "Disconnected floor."
    assert all(c in "#.drPE" for row in cells for c in row)
    assert all(cells[y][x] in "#E" for x in range(WIDTH) for y in (0, HEIGHT - 1))
    assert all(cells[y][x] == "#" for y in range(HEIGHT) for x in (0, WIDTH - 1))
    # Find an actual route collecting every red before entering a locked exit.
    red_bits = {p: 1 << i for i, p in enumerate(sorted(reds))}
    state = (*start, 0)
    queue, parents = deque([state]), {state: None}
    goal = None
    while queue:
        state = x, y, mask = queue.popleft()
        if (x, y) in exits:
            goal = state
            break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            point = nx, ny = x + dx, y + dy
            if point not in walkable or (point in exits and mask != 7):
                continue
            candidate = (nx, ny, mask | red_bits.get(point, 0))
            if candidate not in parents:
                parents[candidate] = state
                queue.append(candidate)
    assert goal is not None, "No complete three-red route before exit."
    route = []
    while goal is not None:
        route.append(list(goal[:2]))
        goal = parents[goal]
    route.reverse()
    return {"width": WIDTH, "height": HEIGHT, "required_reds": 3,
            "total_reds": 3, "spawn_xy": list(start), "reds_xy": sorted(reds),
            "exit_xy": sorted(exits), "walkable_cells": len(walkable),
            "all_walkable_connected": True, "all_reds_require_digging": True,
            "intro_red_precedes_branches": True,
            "solution_route_xy": route, "solution_steps": len(route) - 1,
            "rows_top_to_bottom": ["".join(r) for r in reversed(cells)]}


def write_layout_diagram(report):
    """A separate annotated design drawing; never embedded in sprite pixels."""
    tile, left, top = 36, 56, 102
    colors = {"#": "#304438", ".": "#a6b49c", "d": "#a16136",
              "r": "#a6b49c", "P": "#a6b49c", "E": "#d5b564"}
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="832" height="724" viewBox="0 0 832 724">',
             '<rect width="832" height="724" fill="#14231d"/>',
             '<g font-family="Arial,sans-serif" fill="#edf1e5">',
             '<text x="56" y="41" font-size="25">ANGKOR / THE COURTYARD</text>',
             '<text x="56" y="69" font-size="14" fill="#b4c2b4">20 × 14 cells · layout study · collect 3 reds to open the north exit</text>']
    for row, line in enumerate(report["rows_top_to_bottom"]):
        for x, value in enumerate(line):
            px, py = left + x * tile, top + row * tile
            parts.append(f'<rect x="{px}" y="{py}" width="35" height="35" rx="2" fill="{colors[value]}"/>')
            if value == "r":
                parts.append(f'<path d="M{px+18},{py+7} l11,11 -11,11 -11,-11 Z" fill="#ef3b43"/>')
            if value == "P":
                parts.append(f'<circle cx="{px+18}" cy="{py+18}" r="12" fill="none" stroke="#ffe09a" stroke-width="3"/>')
    for x in range(WIDTH):
        parts.append(f'<text x="{left+x*tile+18}" y="94" text-anchor="middle" font-size="10" fill="#a8b7a9">{x}</text>')
    for row in range(HEIGHT):
        parts.append(f'<text x="44" y="{top+row*tile+22}" text-anchor="end" font-size="10" fill="#a8b7a9">{HEIGHT-1-row}</text>')
    parts.extend(['<text x="56" y="639" font-size="15">Gold ring: entry / proposed pad     Brown: diggable dirt     Red: pickup</text>',
                  '<text x="56" y="665" font-size="14" fill="#b4c2b4">Safe tutorial · connected upper return path · no enemies or active traps</text>',
                  f'<text x="56" y="692" font-size="13" fill="#b4c2b4">Validated route: {report["solution_steps"]} grid steps, all three reds collected before exit.</text>',
                  '</g></svg>'])
    (OUT / "courtyard_layout.svg").write_text("\n".join(parts) + "\n")


def material(name, color, metallic=0, roughness=0.8, emission=0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1)
    mat.use_nodes = True
    p = mat.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Roughness"].default_value = roughness
    if emission:
        p.inputs["Emission Color"].default_value = (*color, 1)
        p.inputs["Emission Strength"].default_value = emission
    return mat


def collection(scene, name):
    col = bpy.data.collections.new(name)
    scene.collection.children.link(col)
    return col


def box(name, dimensions, center, mat, col, bevel=0.025):
    x, y, z = (v / 2 for v in dimensions)
    vertices = [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z),
                (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]
    faces = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
             (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    mesh = bpy.data.meshes.new(name + "Mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(mat)
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.location = center
    if bevel:
        mod = obj.modifiers.new("Small readable edge", "BEVEL")
        mod.width, mod.segments = bevel, 2
    return obj


def linked(source, name, location, col):
    obj = source.copy()
    obj.name = name
    col.objects.link(obj)
    obj.location = location
    return obj


def xyz(x, y, z=0):
    return (x - (WIDTH - 1) / 2, (y - (HEIGHT - 1) / 2) * PITCH, z)


def camera(scene, name, target, span, size):
    data = bpy.data.cameras.new(name)
    data.type, data.ortho_scale = "ORTHO", span
    data.clip_end = 250
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = Vector(target) + Vector((0, -35, 35))
    obj.rotation_euler = (math.pi / 4, 0, 0)
    scene.camera = obj
    scene.render.resolution_x, scene.render.resolution_y = size
    return obj


def lighting(scene):
    col = collection(scene, "Lighting | " + scene.name)
    for name, location, energy, size, color in (
        ("Soft warm key", (-9, -7, 18), 2200, 12, (1, 0.88, 0.69)),
        ("Cool fill", (10, 6, 14), 1600, 10, (0.73, 0.86, 1)),
    ):
        data = bpy.data.lights.new(name, "AREA")
        data.energy, data.shape, data.size, data.color = energy, "DISK", size, color
        obj = bpy.data.objects.new(name, data)
        col.objects.link(obj)
        obj.location = location
        obj.rotation_euler = (-obj.location).to_track_quat("-Z", "Y").to_euler()
    world = bpy.data.worlds.new(scene.name + " World")
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.055, 0.085, 0.067, 1)
    world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.5
    scene.world = world


def setup(scene):
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA"
    scene.render.image_settings.color_depth = "8"
    scene.render.film_transparent = True
    scene.render.image_settings.compression = 35
    scene.view_settings.view_transform = "AgX"
    lighting(scene)


def gem(name, center, mat, col):
    mesh = bpy.data.meshes.new("RedMarkerMesh")
    verts = [(0, 0, 0.68), (0.29, 0, 0.35), (0, 0.29, 0.35),
             (-0.29, 0, 0.35), (0, -0.29, 0.35), (0, 0, 0.04)]
    faces = [(0, i, 1 if i == 4 else i + 1) for i in range(1, 5)]
    faces += [(5, 1 if i == 4 else i + 1, i) for i in range(1, 5)]
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(mat)
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.location = center
    obj["role"] = "graybox red pickup marker; not final gem art"
    return obj


def ring(name, center, mat, col):
    # Flat elliptical geometry compensates ground projection only.
    verts, faces = [], []
    for i in range(48):
        a = math.tau * i / 48
        for radius in (0.40, 0.47):
            verts.append((math.cos(a) * radius, math.sin(a) * radius * PITCH, 0))
    for i in range(48):
        j = (i + 1) % 48
        faces.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(mat)
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.location = center
    return obj


def explorer(col):
    path = ROOT / "Assets/Art/Gameplay/Angkor/explorer_walk_down_0.png"
    img = bpy.data.images.load(str(path), check_existing=True)
    img.pack()
    mat = bpy.data.materials.new("Existing explorer | scale reference only")
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    nodes.clear()
    tex = nodes.new("ShaderNodeTexImage")
    tex.image = img
    transparent = nodes.new("ShaderNodeBsdfTransparent")
    emit = nodes.new("ShaderNodeEmission")
    mix = nodes.new("ShaderNodeMixShader")
    output = nodes.new("ShaderNodeOutputMaterial")
    links.new(tex.outputs["Color"], emit.inputs["Color"])
    links.new(tex.outputs["Alpha"], mix.inputs[0])
    links.new(transparent.outputs[0], mix.inputs[1])
    links.new(emit.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], output.inputs["Surface"])
    mesh = bpy.data.meshes.new("Explorer scale card")
    w, h = 0.65, 1.04
    mesh.from_pydata([(-w/2, -h*0.04, 0), (w/2, -h*0.04, 0),
                     (w/2, h*0.96, 0), (-w/2, h*0.96, 0)], [], [(0, 1, 2, 3)])
    mesh.uv_layers.new()
    for loop, uv in zip(mesh.uv_layers.active.data, ((0, 0), (1, 0), (1, 1), (0, 1))):
        loop.uv = uv
    mesh.materials.append(mat)
    obj = bpy.data.objects.new("Explorer | existing packed sprite, 1.04-cell reference", mesh)
    col.objects.link(obj)
    obj.location = xyz(3, 2, 0.04)
    obj.rotation_euler = (math.pi / 4, 0, 0)


def render(scene, filename):
    scene.render.filepath = str(OUT / filename)
    bpy.ops.render.render(write_still=True, scene=scene.name)
    print("PREVIEW_WRITTEN", filename, flush=True)


def projected_pitch(scene, cam):
    scene.view_layers[0].update()
    pts = [world_to_camera_view(scene, cam, Vector(p)) for p in ((0, 0, 0), (1, 0, 0), (0, PITCH, 0))]
    px = abs(pts[1].x - pts[0].x) * scene.render.resolution_x
    py = abs(pts[2].y - pts[0].y) * scene.render.resolution_y
    assert abs(px / py - 1) < 0.0001, (px, py)
    return {"x_pixels": px, "y_pixels": py, "ratio": px / py}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--replace-draft", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    if DRAFT.exists() and not args.replace_draft:
        raise SystemExit("Draft already exists. Inspect edits before using --replace-draft.")
    if Path(bpy.data.filepath).resolve() != MASTER.resolve():
        raise SystemExit("Load the existing oblique master before running this script.")
    before = hashlib.sha256(MASTER.read_bytes()).hexdigest()
    OUT.mkdir(parents=True, exist_ok=True)
    cells = layout()
    report = validate_layout(cells)

    # Keep the loaded setup as an inspectable scene; save only to the separate draft.
    original = bpy.context.scene
    original.name = "00 | Original setup (preserved)"
    scene = bpy.data.scenes.new("02 | Courtyard graybox")
    setup(scene)
    kit_scene = bpy.data.scenes.new("01 | Calibration 3x3")
    setup(kit_scene)
    kit = collection(kit_scene, "Kit | reusable source meshes")
    grid = collection(scene, "MapPreview | linked floor and wall instances")
    markers = collection(scene, "Markers | dirt, red pickups, entry and exit")
    stone = material("Graybox | pale green stone", (0.34, 0.39, 0.32))
    wall_mat = material("Graybox | muted olive wall", (0.19, 0.24, 0.17))
    dirt_mat = material("Graybox | diggable brown earth", (0.29, 0.125, 0.055))
    red_mat = material("Marker | red pickup", (0.8, 0.025, 0.045), 0.15, 0.27, 0.2)
    gold = material("Marker | entry gold", (0.82, 0.52, 0.11), 0.25, 0.4, 0.25)
    gate_mat = material("Graybox | gate dark stone", (0.075, 0.10, 0.082))
    floor = box("KIT_floor | 1 logical cell", (1, PITCH, 0.12), (0, 0, -0.06), stone, kit, 0.018)
    wall = box("KIT_wall | short 0.42m cap", (1, PITCH, 0.42), (0, PITCH, 0.21), wall_mat, kit, 0.035)
    for y in range(-1, 2):
        for x in range(-1, 2):
            if (x, y) != (0, 0):
                linked(floor, f"Calibration floor {x},{y}", (x, y * PITCH, -0.06), kit)
    calib_cam = camera(kit_scene, "Calibration camera", (0, 0, 0), 4.2, (768, 768))
    report["calibration_pitch"] = projected_pitch(kit_scene, calib_cam)

    walkable = {(x, y) for y, row in enumerate(cells) for x, c in enumerate(row) if c != "#"}
    boundary = {(x, y) for x in range(WIDTH) for y in range(HEIGHT)
                if (x, y) not in walkable and any((x+dx, y+dy) in walkable
                for dx in (-1, 0, 1) for dy in (-1, 0, 1))}
    for x, y in sorted(walkable | boundary):
        obj = linked(floor, f"Floor [{x:02},{y:02}]", xyz(x, y, -0.06), grid)
        obj["grid_x"], obj["grid_y"] = x, y
        if (x, y) in boundary:
            obj = linked(wall, f"Wall [{x:02},{y:02}]", xyz(x, y, 0.21), grid)
            obj["grid_x"], obj["grid_y"] = x, y
    for y, row in enumerate(cells):
        for x, c in enumerate(row):
            if c == "d":
                obj = box(f"Diggable dirt [{x},{y}]", (0.94, PITCH * 0.94, 0.18), xyz(x,y,0.09), dirt_mat, markers, 0.06)
                obj["grid_x"], obj["grid_y"] = x, y
            elif c == "r":
                obj = gem(f"Red pickup [{x},{y}]", xyz(x, y), red_mat, markers)
                obj["grid_x"], obj["grid_y"] = x, y
    ring("Entrance pad | decorative checkpoint proposal", xyz(3, 2, 0.025), gold, markers)
    explorer(markers)
    # The wide gate is separate from one-cell wall caps. All states remain markers.
    gate_center = Vector(xyz(9.5, 13))
    box("Exit | closed two-cell marker", (1.82, 0.35, 0.9), gate_center + Vector((0, 0, 0.45)), gate_mat, markers)
    for dx in (-1.04, 1.04):
        box("Exit pier", (0.25, 0.62, 1.05), gate_center + Vector((dx, 0, 0.525)), stone, markers)
    box("Exit lintel", (2.35, 0.62, 0.2), gate_center + Vector((0, 0, 1.1)), stone, markers)
    for dx in (-0.44, 0, 0.44):
        socket = gem("Exit socket | unlit", gate_center + Vector((dx, -0.23, 0.35)), gate_mat, markers)
        socket.scale = (0.44, 0.44, 0.44)
    overview = camera(scene, "Overview | fixed 45 degrees, no yaw", (0, 0, 0.15), 22.8, (1600, 1200))
    report["overview_pitch"] = projected_pitch(scene, overview)
    # Scene copies share objects; adjusting only the camera keeps the same graybox.
    close = bpy.data.scenes.new("03 | Phone-scale crop")
    for col in scene.collection.children:
        close.collection.children.link(col)
    close.world = scene.world
    close.render.engine = "BLENDER_EEVEE"
    close.render.resolution_percentage = 100
    close.render.image_settings.file_format = "PNG"
    close.render.image_settings.color_mode = "RGBA"
    close.render.film_transparent = True
    close.view_settings.view_transform = "AgX"
    close_cam = camera(close, "Phone crop | 13 by 7.3125 cells", xyz(5.5, 4.5), 13, (1280, 720))
    report["phone_pitch"] = projected_pitch(close, close_cam)

    report.update({"scope": "Approved stages 1-2: calibration and graybox only",
                   "blender_ground_pitch": [1, PITCH], "wall_height": 0.42,
                   "coordinate_mapping": "Blender=(x-9.5, (y-6.5)*sqrt(2), z); row=13-y",
                   "master_sha256": before, "preview_only": True,
                   "floor_mesh_shared_by_instances": True})
    (OUT / "layout_and_calibration.json").write_text(json.dumps(report, indent=2) + "\n")
    (OUT / "courtyard_layout.txt").write_text("\n".join(report["rows_top_to_bottom"]) + "\n")
    write_layout_diagram(report)
    scene["scope"] = report["scope"]
    scene["grid_width"], scene["grid_height"] = WIDTH, HEIGHT
    scene["ground_y_pitch"] = PITCH
    scene["required_reds"] = 3
    scene["readme"] = "See docs/COURTYARD_GRAYBOX.md. Preview only, no Unity installation."
    bpy.context.window.scene = scene
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type == "VIEW_3D":
                area.spaces.active.region_3d.view_perspective = "CAMERA"
                area.spaces.active.shading.color_type = "MATERIAL"
    bpy.ops.wm.save_as_mainfile(filepath=str(DRAFT))
    render(kit_scene, "calibration_3x3.png")
    render(scene, "courtyard_overview.png")
    render(close, "courtyard_phone_crop.png")
    assert hashlib.sha256(MASTER.read_bytes()).hexdigest() == before
    print("GRAYBOX_COMPLETE", json.dumps(report), flush=True)


if __name__ == "__main__":
    main()
