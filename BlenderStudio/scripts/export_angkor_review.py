"""Render crop and isolated size proofs from the saved visual prototype.

No Unity installation. Source kit/materials stay shared and packed in the blend.
"""
import json
from pathlib import Path
import sys
import math

import bpy

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import build_angkor_visual as art


def scene(name,collection,target,span,size,transparent=True):
    s=art.setup_scene(name,target,span,size)
    objects=art.col(name+' objects',s)
    art.instance(collection,name+' source',(0,0,0),objects)
    s.render.film_transparent=transparent
    # Keep sample alpha free of glow outside the geometry.
    if transparent:s.compositing_node_group=None
    return s


def main():
    path=Path(bpy.data.filepath)
    if path.resolve()!=art.BLEND.resolve():raise SystemExit('Open Angkor_Visual_Prototype.blend first.')
    out=art.OUT
    crop=bpy.data.scenes['01 / Cropped visual prototype']
    art.render(crop,'angkor_crop_1920.png',(1920,1080))
    art.render(crop,'angkor_crop_1280.png',(1280,720))
    entries=[
        ('Review / floor 128','KIT / floor 00',(0,0,.02),1.0,(128,128),'floor_128.png'),
        ('Review / wall 128','KIT / masonry cap 01',(0,0,.30),1.55,(128,128),'wall_128.png'),
        ('Review / earth 128','KIT / soft earth 00',(0,0,.10),1.2,(128,128),'dirt_128.png'),
        ('Review / ruby 128','KIT / ruby pickup',(0,0,.40),1.2,(128,128),'red_diamond_128.png'),
        ('Review / explorer','KIT / painted explorer idle',(0,.43,.43),1.45,(160,256),'explorer_160x256.png'),
    ]
    report=[]
    for name,source,target,span,size,filename in entries:
        old=bpy.data.scenes.get(name)
        if old:bpy.data.scenes.remove(old)
        s=scene(name,bpy.data.collections[source],target,span,size)
        art.render(s,filename)
        report.append({'file':filename,'pixels':list(size),'source_collection':source,
                       'ortho_scale':span,'camera_target':list(target),
                       'status':'size/readability proof only; shipping framing and pivot not yet approved'})
    # Present the real modular pieces together, independently of the room layout.
    sheet=art.setup_scene('03 / Reusable kit review',(0,0,.25),13.4,(1600,1000))
    objects=art.col('Kit review instances',sheet)
    positions=[('KIT / floor 00',(-4,3,0)),('KIT / floor 02',(-2,3,0)),
               ('KIT / masonry cap 01',(0,3,0)),('KIT / soft earth 00',(2,3,0)),
               ('KIT / ruby pickup',(4,3,0)),('KIT / carved Angkor arch',(-3,-1.5,0)),
               ('KIT / warm decorative torch',(0,-1.5,0)),('KIT / entrance sun pad',(2,-1.5,0)),
               ('KIT / painted explorer idle',(2,-1.5,.10)),('KIT / painted jungle 0',(4,-1.5,0))]
    for source,p in positions:art.instance(bpy.data.collections[source],source+' review',p,objects)
    art.render(sheet,'reusable_kit.png')
    (out/'review_exports.json').write_text(json.dumps(report,indent=2)+'\n')
    crop.render.resolution_x,crop.render.resolution_y=1920,1080
    crop.render.filepath=str(out/'angkor_crop_1920.png')
    bpy.context.window.scene=crop
    bpy.ops.wm.save_as_mainfile(filepath=str(art.BLEND))
    print('REVIEW_EXPORT_COMPLETE',len(report),'samples',flush=True)


if __name__=='__main__':main()
