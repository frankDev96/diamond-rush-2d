"""Expand the saved illustrated crop's kit into a separate full-map review draft.

Load Angkor_Visual_Prototype.blend before running. Never writes Unity assets.
"""
import argparse
from collections import deque
import json
import math
from pathlib import Path
import random
import sys

import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import build_angkor_visual as art

ROOT=HERE.parents[1]
SOURCE=ROOT/'BlenderStudio/Angkor_Visual_Prototype.blend'
DEST=ROOT/'BlenderStudio/Angkor_Full_Map.blend'
OUT=ROOT/'BlenderStudio/renders/AngkorFullMap'
W,H=40,26


def layout():
    crop,crop_dirt=art.crop_layout()
    walk={(x+2,y+2) for x,y in crop}
    dirt={(x+2,y+2) for x,y in crop_dirt}
    rooms=[]
    def room(name,x0,y0,x1,y1):
        walk.update((x,y) for x in range(x0,x1+1) for y in range(y0,y1+1))
        if name:rooms.append({'name':name,'bounds':[x0,y0,x1,y1]})
    rooms.append({'name':'Entrance and first dig corridor','bounds':[3,2,13,9]})
    room('Carved hall',4,18,13,24)
    room('Central courtyard',17,11,23,17)
    room('Upper chamber',18,21,23,24)
    room('Eastern chamber',28,12,34,18)
    room('Upper east alcove',36,19,38,22)
    room('Southern courtyard',19,2,28,7)
    room('Lower east alcove',33,4,38,8)
    for bounds in [(8,10,9,17),(9,11,18,12),(13,19,18,20),(20,18,21,20),
                   (24,13,28,14),(34,19,37,20),(30,7,31,12),
                   (28,7,33,8),(14,6,19,7)]:room(None,*bounds)
    exit_cells={(8,25),(9,25)};walk|=exit_cells
    reds={(8,6),(6,21),(31,16)}
    for x,y in [(6,21),(31,16)]:
        dirt.update((x+dx,y+dy) for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])
    spawn=(8,3)
    assert dirt<=walk and reds<=walk
    rows=[['#']*W for _ in range(H)]
    for x,y in walk:rows[y][x]='.'
    for x,y in dirt:rows[y][x]='d'
    for x,y in reds:rows[y][x]='r'
    for x,y in exit_cells:rows[y][x]='E'
    rows[spawn[1]][spawn[0]]='P'
    return walk,dirt,reds,spawn,exit_cells,rooms,rows


def validate(walk,dirt,reds,spawn,exits):
    def flood(block_dirt):
        seen={spawn};q=deque([spawn])
        while q:
            x,y=q.popleft()
            for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                p=x+dx,y+dy
                if p in seen or p not in walk or (block_dirt and p in dirt):continue
                seen.add(p);q.append(p)
        return seen
    assert flood(False)==walk
    assert not reds&flood(True)
    bits={p:1<<i for i,p in enumerate(sorted(reds))}
    start=(*spawn,0);parents={start:None};q=deque([start]);goal=None
    while q:
        state=x,y,mask=q.popleft()
        if (x,y) in exits:goal=state;break
        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            p=x+dx,y+dy
            if p not in walk or (p in exits and mask!=7):continue
            next_state=(*p,mask|bits.get(p,0))
            if next_state in parents:continue
            parents[next_state]=state;q.append(next_state)
    assert goal is not None
    route=[]
    while goal is not None:route.append(list(goal[:2]));goal=parents[goal]
    return list(reversed(route))


def world(x,y,z=0):return (x-19.5,(y-13)*art.PITCH,z)


def render(scene,name,size):
    scene.render.resolution_x,scene.render.resolution_y=size
    scene.render.filepath=str(OUT/name)
    bpy.ops.render.render(write_still=True,scene=scene.name)
    print('FULL_MAP_RENDERED',name,flush=True)


def shared_camera_scene(name,source,target,span,size):
    s=art.setup_scene(name,target,span,size)
    # Preserve the same world and light arrangement across all views.
    for c in list(s.collection.children):
        if c.name.startswith('Lighting /'):s.collection.children.unlink(c)
    for c in source.collection.children:s.collection.children.link(c)
    s.world=source.world
    return s


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--replace',action='store_true')
    args=parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    if Path(bpy.data.filepath).resolve()!=SOURCE.resolve():raise SystemExit('Load the saved visual prototype first.')
    if DEST.exists() and not args.replace:raise SystemExit('Full map exists; preserve edits before --replace.')
    OUT.mkdir(parents=True,exist_ok=True)
    walk,dirt,reds,spawn,exits,rooms,rows=layout()
    route=validate(walk,dirt,reds,spawn,exits)
    kit_manifest=json.loads((art.OUT/'prototype_manifest.json').read_text())['collections']
    kit={k:[bpy.data.collections[n] for n in v] if isinstance(v,list) else bpy.data.collections[v] for k,v in kit_manifest.items()}
    # Use the existing asset materials; never regenerate or replace the crop's kit.
    art.M['leaf_dark']=bpy.data.materials['leaf_dark']
    scene=art.setup_scene('04 / Angkor full-map overview',world(19.5,13.8),45.5,(2048,1280))
    grid=art.col('FullMap / linked kit instances',scene)
    objects=art.col('FullMap / separate interactive objects',scene)
    decor=art.col('FullMap / exterior jungle and landmarks',scene)
    # Directional illumination makes the large map consistent with the crop without
    # a bright center and dark distant chambers from a small local area light.
    lights=next(c for c in scene.collection.children if c.name.startswith('Lighting /'))
    for obj in lights.objects:
        obj.data.energy*=5
        obj.data.size*=3
        obj.location*=2.2
    art.box('deep jungle ground',world(19.5,13,-.25),(55,52,.2),art.M['leaf_dark'],decor,0)
    boundary={(x,y) for x in range(W) for y in range(H+1) if (x,y) not in walk and any((x+dx,y+dy) in walk for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])}
    for x,y in sorted(walk|boundary):
        key=x*97+y*23
        # The southwest prototype keeps its original per-cell material choices.
        if 2<=x<=15 and 1<=y<=10:key=(x-2)*97+(y-2)*23
        tile=art.instance(kit['floors'][key%6],f'Floor [{x:02},{y:02}]',world(x,y),grid)
        tile['grid_x'],tile['grid_y']=x,y
        if (x,y) in boundary:art.instance(kit['walls'][key%3],f'Wall [{x:02},{y:02}]',world(x,y),grid)
        if (x,y) in dirt:art.instance(kit['dirt'][key%3],f'Diggable earth [{x:02},{y:02}]',world(x,y),objects)
    for x,y in sorted(reds):art.instance(kit['gem'],f'Required red [{x},{y}]',world(x,y),objects)
    art.instance(kit['pad'],'Entrance pad / visual proposal',world(*spawn),objects)
    art.instance(kit['hero'],'Explorer / spawn',world(*spawn,.10),objects,1.12)
    arches=[(8.5,9.1,'Entrance passage'),(8.5,25,'North exit'),(20.5,24.6,'Upper chamber'),(31,18.6,'East chamber')]
    for x,y,name in arches:art.instance(kit['arch'],name+' / architectural arch',world(x,y),decor)
    # Distinguish the exit with a separate closed stone door and three dark sockets.
    stone=bpy.data.materials['paint_cap'];dark=bpy.data.materials['groove']
    trim=bpy.data.materials['stone_gold']
    art.box('Exit door / dark frame',world(8.5,25,.49),(1.80,.23,.96),dark,objects,.04)
    for dx in [-.43,.43]:
        art.box('Exit door / carved leaf',world(8.5+dx,24.96,.49),(.82,.25,.88),stone,objects,.035)
    for dz in [.12,.85]:
        art.box('Exit door / aged stone band',world(8.5,24.80,dz),(1.68,.045,.055),trim,objects,.012)
    for dx in [-.4,0,.4]:
        o=art.box('Exit / unlit diamond socket',world(8.5+dx,24.80,.58),(.18,.03,.18),dark,objects,.015)
        o.rotation_euler.y=math.pi/4
    torch_positions=[(6.6,3.9),(10.4,3.9),(6.5,8.7),(10.5,8.7),
                     (4.5,18.4),(12.5,18.4),(6.8,24.5),(10.2,24.5),
                     (17.4,11.4),(22.6,16.5),(18.5,23.7),(22.5,23.7),
                     (28.4,12.4),(33.6,17.6),(19.5,2.5),(27.5,6.5),(37.5,7.5)]
    for x,y in torch_positions:art.instance(kit['torch'],f'Decorative torch {x},{y}',world(x,y),decor)
    rng=random.Random(991)
    for x in range(-1,41):
        for y in range(0,28):
            if (x,y) in walk or (x,y) in boundary:continue
            near=min(abs(x-wx)+abs(y-wy) for wx,wy in walk)
            if near>3 or rng.random()>.77:continue
            plant=art.instance(kit['plants'][(x*17+y)%4],f'Jungle [{x},{y}]',world(x+rng.uniform(-.18,.18),y+rng.uniform(-.18,.18),-.05),decor,rng.uniform(.8,1.1))
            if rng.random()<.5:plant.scale.x*=-1
    # Foliage carries the exterior detail; no detached root props in the void.
    frame=shared_camera_scene('05 / Full-map mobile framing',scene,world(19.5,13.8),53.5,(1920,1080))
    entrance=shared_camera_scene('06 / Entrance detail in full map',scene,world(8,6.45),15.7,(1920,1080))
    hall=shared_camera_scene('07 / Carved hall detail',scene,world(9,21.5),14.5,(1920,1080))
    east=shared_camera_scene('08 / Eastern chamber detail',scene,world(31,15.5),14.5,(1920,1080))
    scene.view_layers[0].update()
    points=[world_to_camera_view(scene,scene.camera,Vector(p)) for p in [(0,0,0),(1,0,0),(0,art.PITCH,0)]]
    px=(points[1].x-points[0].x)*2048;py=(points[2].y-points[0].y)*1280
    assert abs(px/py-1)<.0001
    report={'width':W,'height':H,'rooms':rooms,'required_reds':3,'total_reds':3,
            'red_cells':sorted(reds),'spawn':list(spawn),'exit_cells':sorted(exits),
            'walkable_cells':len(walk),'dirt_cells':len(dirt),'all_floor_connected':True,
            'all_reds_require_digging':True,'solution_route_xy':route,'solution_steps':len(route)-1,
            'rows_top_to_bottom':[''.join(row) for row in reversed(rows)],
            'projection_pitch_pixels':[px,py], 'source_kit':str(SOURCE.relative_to(ROOT)),
            'status':'complete art/layout draft for review; user visual acceptance and Unity integration pending'}
    (OUT/'full_map_manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    (OUT/'full_map_layout.txt').write_text('\n'.join(report['rows_top_to_bottom'])+'\n')
    scene['scope']=report['status'];scene['logical_grid']='40 x 26';scene['required_reds']=3
    bpy.context.window.scene=scene
    bpy.ops.wm.save_as_mainfile(filepath=str(DEST))
    render(scene,'angkor_full_map_2048.png',(2048,1280))
    render(frame,'angkor_full_map_16x9.png',(1920,1080))
    render(entrance,'entrance_detail.png',(1920,1080))
    render(hall,'carved_hall_detail.png',(1920,1080))
    render(east,'eastern_chamber_detail.png',(1920,1080))
    print('FULL_MAP_COMPLETE',len(walk),'walkable cells;',len(route)-1,'solution steps',flush=True)


if __name__=='__main__':main()
