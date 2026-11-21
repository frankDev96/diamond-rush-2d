"""Architecture-only crop revision; load the original prototype, preserve all prior files."""
import argparse
import json
import math
from pathlib import Path
import sys

import bpy
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import build_angkor_visual as art

ROOT=HERE.parents[1]
DEST=ROOT/'BlenderStudio/Angkor_Crop_Architecture_R02.blend'
OUT=ROOT/'BlenderStudio/renders/AngkorArchitectureR02'


def world(x,y,z=0):
    return (x-6,(y-4)*art.PITCH,z)


def relief_face(c,x,y,z,scale=1):
    def p(a,b,d):return (x+a*scale,y+b*scale,z+d*scale)
    art.ellipsoid('carved guardian face',p(0,0,0),(.25*scale,.12*scale,.33*scale),art.M['stone_gold'],c)
    art.ellipsoid('nose ridge',p(0,-.12,-.005),(.045*scale,.065*scale,.13*scale),art.M['stone_lite'],c)
    for side in [-1,1]:
        art.line('serene eye', [p(side*.05,-.12,.06),p(side*.12,-.12,.035),p(side*.19,-.10,.065)],.012*scale,art.M['groove'],c)
        art.line('eyebrow relief',[p(side*.035,-.12,.13),p(side*.12,-.115,.17),p(side*.21,-.08,.13)],.023*scale,art.M['stone_lite'],c)
        art.ellipsoid('carved ear',p(side*.26,.01,-.025),(.055*scale,.07*scale,.15*scale),art.M['stone_gold'],c)
    art.line('quiet smile',[p(-.1,-.105,-.15),p(0,-.13,-.17),p(.1,-.105,-.15)],.012*scale,art.M['groove'],c)
    for i in range(5):
        dx=(i-2)*.075
        art.ellipsoid('lotus crown petal',p(dx,.005,.31+(.10-abs(dx))*.7),(.055*scale,.075*scale,.14*scale),art.M['stone_lite'],c)


def front_rosette(c,x,y,z,r):
    for i in range(8):
        a=i*math.tau/8
        o=art.ellipsoid('lotus rosette petal',(x+math.sin(a)*r*.48,y,z+math.cos(a)*r*.48),(r*.23,.022,r*.48),art.M['stone_gold'],c,12,8)
        o.rotation_euler.y=a
    art.ellipsoid('rosette center',(x,y-.03,z),(r*.20,.035,r*.20),art.M['stone_lite'],c)


def gateway():
    c=art.col('R02 / carved temple gateway')
    for side in [-1,1]:
        x=side*1.34
        for z,sx,sy,sz in [(.10,.72,.85,.2),(.24,.60,.73,.12),(.88,.46,.60,1.16),(1.46,.58,.73,.14),(1.61,.72,.84,.16)]:
            art.rock('stepped gateway pier',(x,0,z),(sx,sy,sz),art.M['paint_cap'],c,round(z*77)+side,.025)
        art.box('recessed pier panel',(x,-.315,.87),(.31,.06,.94),art.M['groove'],c,.025)
        for dx in [-.16,.16]:
            art.line('panel raised edge',[(x+dx,-.36,.43),(x+dx,-.36,1.31)],.021,art.M['stone_lite'],c)
        for z in [.58,.88,1.18]:front_rosette(c,x,-.365,z,.105)
        for dx in [-.26,.26]:
            art.line('pier fluted edge',[(x+dx,-.25,.35),(x+dx,-.25,1.38)],.025,art.M['stone_gold'],c)
    # Layered lintel and Khmer-inspired tapered stone pediment.
    for z,sx,sy,sz in [(1.64,3.24,.78,.16),(1.80,3.46,.88,.14),(1.96,3.20,.70,.18)]:
        art.box('layered carved lintel',(0,0,z),(sx,sy,sz),art.M['paint_wall'],c,.035)
    for i in range(-6,7):front_rosette(c,i*.235,-.455,1.81,.065)
    profile=[(-1.51,1.99),(-1.31,2.15),(-1.14,2.17),(-.95,2.42),(-.69,2.48),(-.49,2.78),(-.25,2.87),(0,3.27),(.25,2.87),(.49,2.78),(.69,2.48),(.95,2.42),(1.14,2.17),(1.31,2.15),(1.51,1.99)]
    n=len(profile);verts=[(x,y,z) for y in [-.30,.30] for x,z in profile]
    faces=[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    o=art.mesh_obj('stepped pediment stone',verts,faces,[art.M['paint_cap']],c)
    bevel=o.modifiers.new('worn pediment edges','BEVEL');bevel.width=.025;bevel.segments=2
    for factor,y in [(1,-.33),(.84,-.365),(.68,-.40)]:
        points=[(x*factor,y,1.99+(z-1.99)*factor) for x,z in profile]
        art.line('nested pediment molding',points,.035,art.M['stone_gold' if factor==.84 else 'stone_lite'],c)
    art.box('guardian niche',(0,-.35,2.32),(.68,.08,.65),art.M['groove'],c,.10)
    relief_face(c,0,-.45,2.35,.78)
    for side in [-1,1]:
        for i in range(3):
            x=side*(.50+i*.22);z=2.22-i*.045
            art.line('scrolling leaf relief',[(x,-.38,z-.09),(x+side*.1,-.40,z+.04),(x+side*.06,-.40,z+.16),(x-side*.04,-.40,z+.17)],.022,art.M['stone_gold'],c)
        art.line('gateway vine',[(side*1.48,.2,2.1),(side*1.58,-.2,1.75),(side*1.64,-.40,1.4),(side*1.53,-.42,1.13)],.025,art.M['moss_dark'],c)
    return c


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--replace',action='store_true')
    args=parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    if Path(bpy.data.filepath).resolve()!=art.BLEND.resolve():raise SystemExit('Load original Angkor_Visual_Prototype.blend first.')
    if DEST.exists() and not args.replace:raise SystemExit('R02 exists: preserve manual edits before --replace.')
    OUT.mkdir(parents=True,exist_ok=True)
    for material in bpy.data.materials:art.M[material.name]=material
    scene=bpy.data.scenes['01 / Cropped visual prototype'];scene.name='01 / Architecture refinement R02'
    gateway_collection=gateway()
    arch=next(o for o in scene.objects if o.name.startswith('Carved arch /'))
    arch.instance_collection=gateway_collection
    # Embellish boundary wall sources, preserving the original cell footprint.
    for variant in range(3):
        c=bpy.data.collections[f'KIT / masonry cap {variant:02}']
        for z in [.08,.43]:
            art.box('wall string course',(0,-art.PITCH*.495,z),(.97,.065,.055),art.M['stone_gold'],c,.012)
        if variant==1:
            art.box('inset relief backing',(0,-.718,.27),(.74,.035,.23),art.M['groove'],c,.015)
            for x in [-.24,0,.24]:front_rosette(c,x,-.751,.27,.085)
        else:
            for x in [-.28,.06]:
                art.line('wall meander carving',[(x-.12,-.737,.34),(x+.12,-.737,.34),(x+.12,-.737,.17),(x,-.737,.17),(x,-.737,.25)],.014,art.M['stone_lite'],c)
    decor=art.col('R02 / boundary architectural accents',scene)
    walk,dirt=art.crop_layout()
    # Short decorated piers sit only on existing non-walkable boundary cells.
    pillar_cells=[(0,3),(0,6),(12,2),(12,5)]
    for x,y in pillar_cells:
        assert (x,y) not in walk
        wx,wy,_=world(x,y)
        for z,size in [(.64,(.84,1.1,.15)),(.86,(.64,.86,.32)),(1.09,(.84,1.1,.15))]:
            art.box('boundary pier tier',(wx,wy,z),size,art.M['paint_cap'],decor,.025)
        relief_face(decor,wx,wy-.46,.85,.43)
        art.box('pier crown',(wx,wy,1.21),(.65,.86,.12),art.M['paint_cap'],decor,.02)
    # Wider vertical framing accommodates the architectural silhouette.
    scene.camera.location=Vector(world(6,5))+Vector((0,-35,35))
    scene.camera.data.ortho_scale=17.1
    scene.render.resolution_x,scene.render.resolution_y=1920,1080
    scene.view_layers[0].update()
    p=[world_to_camera_view(scene,scene.camera,Vector(v)) for v in [(0,0,0),(1,0,0),(0,art.PITCH,0)]]
    ratio=((p[1].x-p[0].x)*1920)/((p[2].y-p[0].y)*1080)
    assert abs(ratio-1)<.0001
    scene['scope']='Architecture-only crop refinement; full-map work held pending crop acceptance'
    scene['layout_changed']=False
    scene.render.filepath=str(OUT/'crop_architecture_1920.png')
    bpy.context.window.scene=scene
    bpy.ops.wm.save_as_mainfile(filepath=str(DEST))
    for name,size in [('crop_architecture_1920.png',(1920,1080)),('crop_architecture_1280.png',(1280,720))]:
        scene.render.resolution_x,scene.render.resolution_y=size
        scene.render.filepath=str(OUT/name)
        bpy.ops.render.render(write_still=True,scene=scene.name)
    report={'scope':scene['scope'],'source':str(DEST.relative_to(ROOT)),'walkable_cells':len(walk),'dirt_cells':len(dirt),'layout_changed':False,'pillar_cells':pillar_cells,'projection_ratio':ratio,'changes':['layered gateway piers','lotus carved lintel','stepped pediment and guardian niche','wall string courses and relief bands','four boundary piers'],'user_visual_acceptance':False}
    (OUT/'architecture_revision.json').write_text(json.dumps(report,indent=2)+'\n')
    print('ARCHITECTURE_R02_COMPLETE',flush=True)


if __name__=='__main__':main()
