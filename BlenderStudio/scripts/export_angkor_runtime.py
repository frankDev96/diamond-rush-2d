"""Export R02 modular art to a staging folder for the authorized Unity installation."""
from pathlib import Path
import json
import math
import sys
import bpy

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import build_angkor_visual as art
ROOT=HERE.parents[1]
OUT=ROOT/'BlenderStudio/renders/AngkorRuntime'


def render_asset(source,name,size,span,target,scale=(1,1,1),opaque=False):
    s=art.setup_scene('Runtime export / '+name,target,span,size)
    s.render.film_transparent=not opaque
    s.compositing_node_group=None
    c=art.col('Export only / '+name,s)
    o=art.instance(source,'Isolated runtime source',(0,0,0),c);o.scale=scale
    s.render.filepath=str(OUT/name)
    bpy.ops.render.render(write_still=True,scene=s.name)
    return {'file':name,'pixels':list(size),'collection':source.name,'ortho_scale':span,'target':list(target),'scale':list(scale),'pivot':[.5,.04] if name.startswith('explorer_') else [.5,.5]}


def main():
    expected=ROOT/'BlenderStudio/Angkor_Crop_Architecture_R02.blend'
    if Path(bpy.data.filepath).resolve()!=expected.resolve():raise SystemExit('Load architecture R02 first.')
    OUT.mkdir(parents=True,exist_ok=True)
    for m in bpy.data.materials:art.M[m.name]=m
    report=[]
    for name,i in [('floor_stone.png',0),('floor_stone_alt.png',2),('floor_moss.png',1),('floor_cracked.png',3)]:
        c=art.col('Runtime full-bleed / '+name)
        art.instance(bpy.data.collections[f'KIT / floor {i:02}'],'floor source',(0,0,0),c)
        art.box('full-bleed mortar',(0,0,-.16),(1.2,art.PITCH*1.2,.05),art.M['mortar'],c,0)
        report.append(render_asset(c,name,(128,128),1,(0,0,-.025)))
    for name,i in [('wall_block.png',1),('wall_top.png',2)]:
        report.append(render_asset(bpy.data.collections[f'KIT / masonry cap {i:02}'],name,(128,128),1.02,(0,0,.21),(1,.68,.7)))
    report.append(render_asset(bpy.data.collections['KIT / soft earth 00'],'dirt_soft.png',(128,128),1.02,(0,0,.08),(1,.9,.5)))
    report.append(render_asset(bpy.data.collections['KIT / ruby pickup'],'red_diamond.png',(128,128),.78,(0,0,.36)))
    report.append(render_asset(bpy.data.collections['KIT / entrance sun pad'],'checkpoint_pad.png',(128,128),1.05,(0,0,.03)))
    report.append(render_asset(bpy.data.collections['KIT / warm decorative torch'],'torch_wall.png',(128,128),1.25,(0,0,.60)))
    report.append(render_asset(bpy.data.collections['KIT / painted jungle 0'],'bush_edge.png',(256,256),2.15,(0,.30,.30)))
    # Opaque tiled jungle with overlapping cutouts on a continuous dark backing.
    jungle=art.col('Runtime dense jungle tile')
    backing=art.mat('runtime jungle backing',(.018,.045,.014),0,1,0,1)
    shader=backing.node_tree.nodes.get('Principled BSDF')
    shader.inputs['Base Color'].default_value=(0,0,0,1)
    art.box('dark jungle tile',(0,0,-.3),(8,8,.1),backing,jungle,0)
    # Replicate an identical pattern beyond every edge, making a periodic tile
    # in the camera's projected coordinates without modifying source PNG pixels.
    for ox in [-1,0,1]:
        for oy in [-1,0,1]:
            for i,(x,y) in enumerate([(-.42,-.35),(.35,.35),(.15,-.12)]):
                art.instance(bpy.data.collections[f'KIT / painted jungle {i}'],'periodic foliage',
                             (x+ox*1.5,(y+oy*1.5-.43*.65)*art.PITCH,0),jungle,.65)
    report.append(render_asset(jungle,'jungle_fill.png',(256,256),1.5,(0,0,.02)))
    # At span 1.4 this portrait frame places the feet at the importer pivot (4%).
    hero=bpy.data.collections['KIT / painted explorer idle']
    report.append(render_asset(hero,'explorer_illustrated_idle.png',(160,256),1.4,(0,.441,.441)))
    # Aligned closed/open frames: the same gateway and camera in both states.
    for opened,name in [(False,'exit_door_closed.png'),(True,'exit_door_open.png')]:
        c=art.col('Runtime gate / '+name)
        art.instance(bpy.data.collections['R02 / carved temple gateway'],'gateway',(0,0,0),c)
        art.box('dark doorway',(0,.07,.77),(2.15,.15,1.54),art.M['groove'],c,.02)
        if not opened:
            for side in [-1,1]:
                x=side*.52
                art.box('closed stone door leaf',(x,-.05,.78),(1.01,.18,1.5),art.M['paint_cap'],c,.025)
                for z in [.33,.83,1.32]:
                    art.box('door recessed panel',(x,-.15,z),(.7,.04,.34),art.M['groove'],c,.015)
                    art.box('door inset stone',(x,-.18,z),(.60,.04,.25),art.M['stone_gold'],c,.015)
        else:
            for j in range(3):
                art.box('exit threshold step',(0,-.24-j*.13,.035+j*.02),(2.1-j*.12,.35,.06),art.M['paint_cap'],c,.012)
        report.append(render_asset(c,name,(384,384),3.8,(0,0,1.35)))
    (OUT/'runtime_export_manifest.json').write_text(json.dumps(report,indent=2)+'\n')
    print('RUNTIME_ASSETS_EXPORTED',len(report),flush=True)


if __name__=='__main__':main()
