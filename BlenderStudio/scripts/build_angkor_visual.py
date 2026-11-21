"""Author the Angkor illustrated Blender prototype outside Unity Assets.

Blender --background --factory-startup --disable-autoexec --python-exit-code 1 \
  --python BlenderStudio/scripts/build_angkor_visual.py -- --preview

Deterministic reusable collection kit, with separate geometry for every object.
--replace permits deliberate regeneration of this task's generated source.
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

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "BlenderStudio/renders/AngkorVisualPrototype"
BLEND = ROOT / "BlenderStudio/Angkor_Visual_Prototype.blend"
PITCH = math.sqrt(2)
M = {}


def mesh_obj(name, verts, faces, materials, col, indices=None):
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    for mat in materials:
        mesh.materials.append(mat)
    if indices:
        for face, idx in zip(mesh.polygons, indices):
            face.material_index = idx
    # Face-local planar UVs keep the painted atlas on editable 3D forms.
    mesh.update()
    uv=mesh.uv_layers.new(name='Painted surface UV')
    for face in mesh.polygons:
        normal=face.normal
        dominant=max(range(3),key=lambda axis:abs(normal[axis]))
        axes=[axis for axis in range(3) if axis!=dominant]
        coords=[mesh.vertices[mesh.loops[i].vertex_index].co for i in face.loop_indices]
        mins=[min(v[a] for v in coords) for a in axes]
        spans=[max(v[a] for v in coords)-mins[j] for j,a in enumerate(axes)]
        for i,v in zip(face.loop_indices,coords):
            uv.data[i].uv=tuple((v[a]-mins[j])/max(spans[j],.00001) for j,a in enumerate(axes))
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    return obj


def mat(name, color, noise=0, roughness=0.85, metallic=0, emission=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    p = n.get('Principled BSDF')
    p.inputs['Base Color'].default_value = (*color, 1)
    p.inputs['Roughness'].default_value = roughness
    p.inputs['Metallic'].default_value = metallic
    p.inputs['Specular IOR Level'].default_value = 0.25
    if noise:
        tex = n.new('ShaderNodeTexNoise')
        tex.inputs['Scale'].default_value = 5
        tex.inputs['Detail'].default_value = 2.8
        ramp = n.new('ShaderNodeValToRGB')
        ramp.color_ramp.elements[0].position = .2
        ramp.color_ramp.elements[0].color = (*(c*(1-noise) for c in color),1)
        ramp.color_ramp.elements[1].position = .8
        ramp.color_ramp.elements[1].color = (*(min(1,c*(1+noise)) for c in color),1)
        l.new(tex.outputs['Fac'], ramp.inputs[0])
        l.new(ramp.outputs['Color'], p.inputs['Base Color'])
        grain = n.new('ShaderNodeTexNoise')
        grain.inputs['Scale'].default_value = 38
        grain.inputs['Detail'].default_value = 2
        bump = n.new('ShaderNodeBump')
        bump.inputs['Strength'].default_value = .16
        bump.inputs['Distance'].default_value = .025
        l.new(grain.outputs['Fac'], bump.inputs['Height'])
        l.new(bump.outputs['Normal'], p.inputs['Normal'])
    if emission:
        p.inputs['Emission Color'].default_value = (*color, 1)
        p.inputs['Emission Strength'].default_value = emission
    return m


def materials():
    defs = {
        'mortar': ((.075,.105,.062), .28),
        'stone': ((.43,.46,.29), .25),
        'stone_lite': ((.57,.58,.38), .21),
        'stone_cool': ((.32,.38,.25), .26),
        'stone_gold': ((.53,.45,.25), .26),
        'groove': ((.055,.073,.037), .1),
        'crack_lite': ((.62,.62,.39), 0),
        'moss': ((.22,.34,.055), .38),
        'moss_lite': ((.38,.49,.085), .25),
        'moss_dark': ((.09,.18,.025), .3),
        'soil': ((.24,.115,.035), .42),
        'soil_lite': ((.39,.215,.075), .36),
        'soil_dark': ((.105,.055,.022), .3),
        'leaf_dark': ((.022,.105,.035), .22),
        'leaf': ((.065,.245,.035), .22),
        'leaf_lite': ((.18,.38,.045), .21),
        'leaf_yellow': ((.30,.43,.06), .15),
        'vein': ((.36,.46,.085), .1),
        'bark': ((.13,.075,.027), .4),
        'bark_lite': ((.27,.17,.059), .3),
        'metal': ((.16,.12,.055), .12),
        'skin': ((.66,.35,.14), .09),
        'skin_lite': ((.83,.49,.22), .05),
        'shirt': ((.65,.51,.25), .12),
        'pants': ((.22,.19,.105), .12),
        'leather': ((.19,.075,.025), .2),
        'leather_lite': ((.38,.18,.055), .15),
        'hat': ((.34,.15,.041), .15),
        'hair': ((.035,.018,.009), .1),
        'eye': ((.95,.89,.69), 0),
        'black': ((.012,.009,.006), 0),
    }
    for name,(color,noise) in defs.items():
        M[name] = mat(name, color, noise)
    M['gold'] = mat('aged gold',(.62,.39,.075),.16,.5,.35)
    M['pad_glow'] = mat('subdued gold rune',(.8,.47,.055),0,.6,0,.55)
    M['fire'] = mat('flame amber',(1,.19,.008),0,.5,0,3)
    M['fire_core'] = mat('flame warm core',(1,.7,.13),0,.5,0,4)
    M['ruby'] = mat('ruby body',(.8,.008,.027),0,.23,.2,.12)
    M['ruby_light'] = mat('ruby crown',(1,.12,.18),0,.19,.15,.2)
    M['ruby_dark'] = mat('ruby pavilion',(.35,.002,.018),0,.28,.1)
    M['spark'] = mat('gem highlight',(1,.73,.64),0,.3,0,1.8)
    atlas_path=ROOT/'BlenderStudio/textures/AngkorVisualPrototype/painted_material_atlas.png'
    if atlas_path.exists():
        atlas=bpy.data.images.load(str(atlas_path));atlas.pack()
        for name,offset in [('paint_floor',(0,.5)),('paint_cap',(.5,.5)),('paint_wall',(0,0)),('paint_soil',(.5,0))]:
            material=mat(name,(.4,.4,.25),0,.95)
            nodes,links=material.node_tree.nodes,material.node_tree.links
            tex=nodes.new('ShaderNodeTexImage');tex.image=atlas;tex.interpolation='Linear';tex.extension='EXTEND'
            mapping=nodes.new('ShaderNodeVectorMath');mapping.operation='MULTIPLY_ADD'
            mapping.inputs[1].default_value=(.492,.492,1)
            mapping.inputs[2].default_value=(offset[0]+.004,offset[1]+.004,0)
            uv=nodes.new('ShaderNodeTexCoord');links.new(uv.outputs['UV'],mapping.inputs[0]);links.new(mapping.outputs[0],tex.inputs['Vector'])
            shader=nodes.get('Principled BSDF')
            links.new(tex.outputs['Color'],shader.inputs['Base Color'])
            M[name]=material


def col(name, scene=None):
    c = bpy.data.collections.new(name)
    if scene:
        scene.collection.children.link(c)
    return c


def box(name, center, size, material, collection, bevel=.03):
    x,y,z = [v/2 for v in size]
    verts = [(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),
             (-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
    faces = [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
    o = mesh_obj(name,verts,faces,[material],collection)
    o.location = center
    if bevel:
        mod = o.modifiers.new('worn edge','BEVEL'); mod.width=bevel;mod.segments=2
    return o


def rock(name, center, size, material, collection, seed, bevel=.03):
    rng=random.Random(seed); x,y,z=size
    a=.12
    outline=[(-.5+a,-.5),(.5-a,-.5),(.5,-.5+a),(.5,.5-a),
             (.5-a,.5),(-.5+a,.5),(-.5,.5-a),(-.5,-.5+a)]
    vertices=[]
    for h in (-z/2,z/2):
        for px,py in outline:
            vertices.append(((px+rng.uniform(-.025,.025))*x,
                             (py+rng.uniform(-.022,.022))*y,h+rng.uniform(-.012,.012)))
    faces=[tuple(reversed(range(8))),tuple(range(8,16))]
    faces += [(i,(i+1)%8,(i+1)%8+8,i+8) for i in range(8)]
    o=mesh_obj(name,vertices,faces,[material],collection);o.location=center
    if bevel:
        m=o.modifiers.new('soft chipped edges','BEVEL');m.width=bevel;m.segments=2
    return o


def line(name, points, radius, material, collection):
    data=bpy.data.curves.new(name,'CURVE');data.dimensions='3D'
    data.resolution_u=1;data.bevel_depth=radius;data.bevel_resolution=1
    spl=data.splines.new('POLY');spl.points.add(len(points)-1)
    for p,co in zip(spl.points,points):p.co=(*co,1)
    data.materials.append(material)
    o=bpy.data.objects.new(name,data);collection.objects.link(o)
    return o


def ellipsoid(name, center, scale, material, collection, segments=16, rings=10):
    verts=[(0,0,1)]
    for j in range(1,rings):
        v=math.pi*j/rings
        for i in range(segments):
            u=math.tau*i/segments
            verts.append((math.sin(v)*math.cos(u),math.sin(v)*math.sin(u),math.cos(v)))
    verts.append((0,0,-1));bot=len(verts)-1
    faces=[(0,1+i,1+(i+1)%segments) for i in range(segments)]
    for j in range(rings-2):
        for i in range(segments):
            a=1+j*segments+i;b=1+j*segments+(i+1)%segments
            faces.append((a,a+segments,b+segments,b))
    faces += [(bot,1+(rings-2)*segments+(i+1)%segments,1+(rings-2)*segments+i) for i in range(segments)]
    o=mesh_obj(name,verts,faces,[material],collection);o.location=center;o.scale=scale
    for face in o.data.polygons:face.use_smooth=True
    return o


def ring(name, center, radius, thickness, material, collection, yscale=1):
    pts=[]
    for i in range(65):
        a=math.tau*i/64;pts.append((center[0]+radius*math.cos(a),center[1]+radius*math.sin(a)*yscale,center[2]))
    return line(name,pts,thickness,material,collection)


def patch(name, center, scale, material, collection, seed):
    rng=random.Random(seed);n=12
    verts=[center]
    for i in range(n):
        a=math.tau*i/n;r=rng.uniform(.7,1)
        verts.append((center[0]+math.cos(a)*scale[0]*r,center[1]+math.sin(a)*scale[1]*r,center[2]+rng.uniform(0,.009)))
    return mesh_obj(name,verts,[(0,i+1,(i+1)%n+1) for i in range(n)],[material],collection)


def leaf(name, start, angle, length, width, lift, collection, color='leaf', seed=0):
    u=Vector((math.cos(angle),math.sin(angle),0));v=Vector((-u.y,u.x,0));origin=Vector(start)
    stations=[0,.2,.45,.7,.9,1]
    verts=[]
    for t in stations:
        p=origin+u*(t*length)+Vector((0,0,lift*math.sin(t*math.pi*.8)))
        w=width*(math.sin(math.pi*t)**.7)
        verts.extend([tuple(p-v*w),tuple(p+Vector((0,0,.05*length*math.sin(math.pi*t)))),tuple(p+v*w)])
    faces=[];idx=[]
    for j in range(len(stations)-1):
        a=j*3;b=a+3
        faces.extend([(a,b,b+1,a+1),(a+1,b+1,b+2,a+2)])
        idx.extend([0,1])
    o=mesh_obj(name,verts,faces,[M[color],M['leaf_lite'] if color!='leaf_dark' else M['leaf']],collection,idx)
    pts=[verts[i*3+1] for i in range(len(stations))]
    line(name+' midrib',pts,.009 if length>.5 else .005,M['vein'],collection)
    # A few broad lateral veins keep the leaf graphic rather than noisy.
    if length>.65:
        for j in (2,3):
            p=Vector(verts[j*3+1]);t=stations[j]
            for side in (-1,1):
                end=p+u*(length*.11)+v*(side*width*.7)
                line(name+' vein',[tuple(p),tuple(end)],.004,M['leaf'],collection)
    return o


def plant(collection, seed, fern=False):
    rng=random.Random(seed)
    if fern:
        for i in range(7):
            a=math.tau*i/7+.2;length=rng.uniform(.65,1.1)
            tip=Vector((math.cos(a)*length,math.sin(a)*length,.22))
            line('fern stem',[(0,0,0),tuple(tip)],.014,M['leaf'],collection)
            for j in range(1,6):
                p=tip*(j/7);w=(1-j/7)*.3+.06
                for side in (-1,1):leaf('fern leaflet',p,a+side*.95,w,.065,.08,collection,'leaf',seed+i+j)
    else:
        for i in range(9):
            a=math.tau*i/9+rng.uniform(-.2,.2)
            leaf('broad jungle leaf',(0,0,.02),a,rng.uniform(.55,1.15),rng.uniform(.16,.29),rng.uniform(.22,.52),collection,
                 rng.choice(['leaf','leaf','leaf_dark','leaf_lite']),seed+i)


def make_floor(variant):
    rng=random.Random(800+variant);c=col(f'KIT / floor {variant:02}')
    box('continuous mortar footprint',(0,0,-.09),(1,PITCH,.12),M['mortar'],c,0)
    slab=rock('worn paving slab',(0,0,-.015),(.985,PITCH*.985,.09),M.get('paint_floor',M[['stone','stone_lite','stone_cool'][variant%3]]),c,variant,.018)
    # Rotate only UVs, preserving projected cell dimensions.
    if 'paint_floor' in M:
        turns=variant%4
        for loop in slab.data.uv_layers.active.data:
            u,v=loop.uv
            for _ in range(turns):u,v=1-v,u
            loop.uv=(u,v)
    for k in range(0 if 'paint_floor' in M else 2):
        sx=rng.choice([-.44,.44]);sy=rng.uniform(-.5,.5)
        points=[(sx,sy,.045),(sx*.55,sy+rng.uniform(-.15,.15),.046),(sx*.2,sy+.19,.045)]
        line('dark fracture',points,.012,M['groove'],c)
        line('fracture rim',[(x+.016,y+.014,z+.001) for x,y,z in points],.004,M['crack_lite'],c)
    if variant%3!=0:
        for k in range(1):
            px=rng.choice([-.37,.37]);py=rng.uniform(-.55,.55)
            patch('ground moss',(px,py,.045),(.09,.13),M['moss' if k%2 else 'moss_dark'],c,variant*50+k)
    return c


def make_wall(variant):
    rng=random.Random(900+variant);c=col(f'KIT / masonry cap {variant:02}')
    box('masonry body',(0,0,.24),(.98,PITCH*.98,.48),M.get('paint_wall',M['mortar']),c,.02)
    for course in range(0 if 'paint_wall' in M else 3):
        z=.08+course*.15
        for side in range(2):
            x=-.25+side*.5
            rock('stone course',(x,-PITCH*.38,z),(.47,PITCH*.24,.14),M['stone_cool' if course%2 else 'stone'],c,variant*50+course*2+side,.018)
            rock('rear stone course',(x,PITCH*.38,z),(.47,PITCH*.24,.14),M['stone'],c,100+variant*50+course*2+side,.018)
    cap=rock('heavy chipped top',(0,0,.50),(.99,PITCH*.99,.18),M.get('paint_cap',M['stone_lite']),c,60+variant,.025)
    if variant%2:
        for loop in cap.data.uv_layers.active.data:loop.uv=(1-loop.uv.x,1-loop.uv.y)
    for i in range(1 if 'paint_cap' in M else 5):
        px=rng.uniform(-.40,.40);py=rng.uniform(-.57,.57)
        patch('cap moss',(px,py,.603),(.10,.13),M['moss_lite' if i%3==0 else 'moss'],c,variant*100+i)
    points=[(-.45,.04,.606),(-.16,-.07,.607),(.03,-.31,.606),(.11,-.68,.6)]
    if 'paint_cap' not in M:line('split cap',points,.014,M['groove'],c)
    if variant==1:
        line('hanging vine',[(-.30,.1,.65),(-.34,-.35,.64),(-.35,-.73,.43),(-.26,-.75,.19)],.025,M['moss_dark'],c)
        for i in range(3):leaf('vine leaf',(-.31,-.71,.25+i*.12),.5+i*2,.18,.07,.03,c,'leaf_lite')
    return c


def make_dirt(variant):
    c=col(f'KIT / soft earth {variant:02}');rng=random.Random(1200+variant)
    rock('crumbly dirt body',(0,0,.085),(.99,PITCH*.99,.19),M.get('paint_soil',M['soil']),c,variant+300,.04)
    for i in range(9):
        x,y=rng.uniform(-.41,.41),rng.uniform(-.57,.57)
        r=rng.uniform(.025,.09)
        ellipsoid('loose earth and pebbles',(x,y,.20),(r,r*.85,r*.45),M['soil_lite' if i%4 else 'soil_dark'],c,8,5)
    for i in range(0 if 'paint_soil' in M else 4):
        x=rng.uniform(-.3,.3);y=rng.uniform(-.48,.48)
        line('earth fissure',[(x,y,.195),(x+.09,y+.11,.195),(x+.04,y+.22,.195)],.012,M['soil_dark'],c)
    return c


def make_gem():
    c=col('KIT / ruby pickup');verts=[(0,-.13,.06)]
    for z,r in ((.46,.31),(.66,.19)):
        for i in range(8):
            a=math.tau*i/8+math.pi/8;verts.append((r*math.cos(a),r*math.sin(a),z))
    faces=[];inds=[]
    for i in range(8):
        j=(i+1)%8
        faces.extend([(0,j+1,i+1),(i+1,j+1,j+9,i+9)])
        inds.extend([2 if i%2 else 0,1 if i%3 else 0])
    faces.append(tuple(range(9,17)));inds.append(1)
    mesh_obj('large readable ruby facets',verts,faces,[M['ruby'],M['ruby_light'],M['ruby_dark']],c,inds)
    line('ruby crown glint',[(-.18,-.08,.67),(-.05,-.18,.67),(.09,-.18,.67)],.014,M['spark'],c)
    return c


def make_torch():
    c=col('KIT / warm decorative torch')
    rock('torch footing',(0,0,.08),(.43,.43,.16),M['stone_gold'],c,555)
    line('bronze shaft',[(0,0,.16),(0,0,.81)],.044,M['metal'],c)
    for z,r in ((.21,.10),(.66,.08),(.83,.17)):
        ring('metal collar',(0,0,z),r,.025,M['gold'],c)
    for i in range(6):
        a=math.tau*i/6
        line('brazier tine',[(0,0,.68),(.17*math.cos(a),.17*math.sin(a),.86)],.022,M['metal'],c)
    def flame(name,scale,offset,material):
        verts=[]
        for z,r,cx in [(0,.05,0),(.14,.125,0),(.31,.072,.04),(.47,.025,.02)]:
            for i in range(8):
                a=math.tau*i/8;verts.append((offset[0]+scale*(cx+math.cos(a)*r),offset[1]+scale*math.sin(a)*r,offset[2]+scale*z))
        verts.append((offset[0]+scale*.09,offset[1],offset[2]+scale*.58))
        faces=[]
        for ring_idx in range(3):
            for i in range(8):
                a=ring_idx*8+i;b=ring_idx*8+(i+1)%8;faces.append((a,b,b+8,a+8))
        faces += [(24+i,24+(i+1)%8,32) for i in range(8)]
        return mesh_obj(name,verts,faces,[material],c)
    flame('tapered amber flame',1,(0,0,.82),M['fire'])
    flame('yellow flame heart',.60,(-.015,-.07,.82),M['fire_core'])
    data=bpy.data.lights.new('torch pool','POINT');data.energy=28;data.color=(1,.36,.055);data.shadow_soft_size=.5
    light=bpy.data.objects.new('torch pool',data);c.objects.link(light);light.location=(0,-.12,1.12)
    return c


def make_pad():
    c=col('KIT / entrance sun pad')
    rock('pad base',(0,0,.02),(.94,PITCH*.94,.10),M['stone_gold'],c,521,.04)
    ring('outer gold ring',(0,0,.081),.41,.027,M['gold'],c,PITCH)
    ring('thin lit ring',(0,0,.09),.32,.012,M['pad_glow'],c,PITCH)
    for i in range(8):
        a=math.tau*i/8
        line('sun glyph',[(.35*math.cos(a),.35*math.sin(a)*PITCH,.09),(.40*math.cos(a),.40*math.sin(a)*PITCH,.09)],.013,M['pad_glow'],c)
    return c


def make_arch():
    c=col('KIT / carved Angkor arch')
    for side in (-1,1):
        x=side*1.18
        for z,sx,sy,sz in ((.10,.55,.75,.20),(.72,.37,.51,1.08),(1.29,.55,.65,.20)):
            rock('arch pillar',(x,0,z),(sx,sy,sz),M.get('paint_cap',M['stone']),c,223+int(z*20)+side)
        # A grooved meander band on the south face.
        for z in (.35,.72,1.06):
            line('pillar carved curl',[(x-.1,-.273,z+.1),(x+.10,-.273,z+.1),(x+.10,-.273,z-.07),(x-.03,-.273,z-.07),(x-.03,-.273,z+.025)],.018,M['groove'],c)
    for i in range(9):
        a=math.pi*i/9;b=math.pi*(i+1)/9
        vertices=[]
        for y in (-.34,.34):
            for r,t in ((1.02,a),(1.30,a),(1.30,b),(1.02,b)):
                vertices.append((r*math.cos(t),y,1.1+.64*r*math.sin(t)))
        o=mesh_obj('arch voussoir',vertices,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[M.get('paint_cap',M['stone_lite'] if i%2 else M['stone'])],c)
        mod=o.modifiers.new('worn arch edge','BEVEL');mod.width=.025;mod.segments=2
    # Stylized face relief is architectural, never a boulder or enemy.
    ellipsoid('guardian relief',(0,-.37,1.76),(.28,.13,.33),M['stone_gold'],c)
    ellipsoid('relief nose',(0,-.51,1.74),(.045,.07,.12),M['stone'],c)
    for side in (-1,1):
        line('closed carved eye',[(side*.07,-.505,1.82),(side*.16,-.49,1.79),(side*.22,-.46,1.82)],.018,M['groove'],c)
        line('carved brow',[(side*.05,-.49,1.91),(side*.15,-.47,1.95),(side*.23,-.43,1.91)],.024,M['stone_lite'],c)
    line('relief mouth',[(-.10,-.48,1.62),(0,-.51,1.60),(.10,-.48,1.62)],.018,M['groove'],c)
    for i in range(6):
        patch('arch moss',(-1.0+i*.4,.04,1.4+.48*math.sin(i/5*math.pi)),(.22,.3),M['moss'],c,100+i)
    line('arch vine',[(1.20,.25,1.5),(1.32,-.12,1.23),(1.05,-.32,.94),(1.20,-.37,.64)],.045,M['bark'],c)
    return c


def make_explorer():
    c=col('KIT / illustrated explorer stand-in')
    # Grounded stylized proportions; this is a modeled prototype, not an animation rig.
    for side in (-1,1):
        ellipsoid('boot',(side*.105,-.045,.10),(.10,.16,.10),M['leather'],c)
        ellipsoid('trouser leg',(side*.10,.015,.29),(.085,.10,.19),M['pants'],c)
        line('boot seam',[(side*.105-.06,-.16,.11),(side*.105+.06,-.16,.11)],.009,M['leather_lite'],c)
    ellipsoid('shirt torso',(0,0,.57),(.22,.14,.25),M['shirt'],c)
    ellipsoid('backpack',(0,.17,.58),(.20,.11,.21),M['leather'],c)
    box('belt',(0,-.015,.42),(.39,.29,.055),M['leather'],c,.018)
    box('belt buckle',(0,-.169,.43),(.07,.024,.055),M['gold'],c,.008)
    for side in (-1,1):
        arm=ellipsoid('shirt sleeve',(side*.245,.0,.62),(.10,.12,.14),M['shirt'],c)
        arm.rotation_euler.y=side*.2
        ellipsoid('forearm',(side*.28,-.02,.48),(.065,.075,.14),M['skin'],c)
        ellipsoid('hand',(side*.29,-.06,.38),(.075,.067,.08),M['skin_lite'],c)
        line('pack strap',[(side*.13,-.08,.77),(side*.14,-.15,.61),(side*.13,-.14,.47)],.027,M['leather'],c)
    box('shirt pocket',(-.07,-.139,.62),(.075,.018,.07),M['stone_gold'],c,.008)
    ellipsoid('neck',(0,0,.81),(.09,.08,.10),M['skin'],c)
    ellipsoid('hair silhouette',(0,.01,.96),(.22,.18,.23),M['hair'],c)
    ellipsoid('face',(0,-.04,.94),(.20,.155,.205),M['skin_lite'],c)
    for side in (-1,1):
        ellipsoid('ear',(side*.20,-.01,.95),(.045,.045,.07),M['skin'],c)
        ellipsoid('eye white',(side*.077,-.181,1.0),(.047,.017,.029),M['eye'],c)
        ellipsoid('pupil',(side*.075,-.198,1.0),(.019,.010,.023),M['black'],c)
        line('eyebrow',[(side*.035,-.188,1.05),(side*.09,-.177,1.07),(side*.13,-.159,1.05)],.015,M['hair'],c)
    ellipsoid('nose',(0,-.20,.94),(.041,.045,.059),M['skin'],c)
    line('small moustache',[(-.07,-.181,.885),(0,-.205,.895),(.07,-.181,.885)],.014,M['hair'],c)
    line('mouth',[(-.035,-.177,.855),(0,-.184,.847),(.035,-.177,.855)],.008,M['leather'],c)
    ellipsoid('fedora brim',(0,0,1.125),(.34,.29,.042),M['hat'],c,24,8)
    crown=rock('fedora crown',(0,.02,1.25),(.39,.34,.25),M['hat'],c,630,.055)
    ring('hat dark band',(0,.02,1.16),.205,.032,M['leather'],c,.82)
    line('crown dent',[(-.09,-.06,1.39),(0,.0,1.355),(.09,.08,1.39)],.014,M['leather'],c)
    return c


def painted_card(name, image_path, uv_bounds, width, height, bottom=0, strength=.65):
    """A camera-facing painted cutout; source PNG is packed without pixel edits."""
    c=col(name)
    image=bpy.data.images.load(str(image_path),check_existing=True);image.pack()
    material=bpy.data.materials.new(name+' paint');material.use_nodes=True
    n,l=material.node_tree.nodes,material.node_tree.links;n.clear()
    tex=n.new('ShaderNodeTexImage');tex.image=image
    transparent=n.new('ShaderNodeBsdfTransparent')
    emit=n.new('ShaderNodeEmission');emit.inputs['Strength'].default_value=strength
    mix=n.new('ShaderNodeMixShader');out=n.new('ShaderNodeOutputMaterial')
    alpha=n.new('ShaderNodeMapRange');alpha.inputs['From Min'].default_value=.08;alpha.inputs['From Max'].default_value=.95;alpha.clamp=True
    l.new(tex.outputs['Color'],emit.inputs[0]);l.new(tex.outputs['Alpha'],alpha.inputs['Value'])
    l.new(alpha.outputs['Result'],mix.inputs[0]);l.new(transparent.outputs[0],mix.inputs[1]);l.new(emit.outputs[0],mix.inputs[2]);l.new(mix.outputs[0],out.inputs['Surface'])
    o=mesh_obj(name+' plane',[(-width/2,bottom,0),(width/2,bottom,0),(width/2,bottom+height,0),(-width/2,bottom+height,0)],[(0,1,2,3)],[material],c)
    u0,v0,u1,v1=uv_bounds
    for loop,uv in zip(o.data.uv_layers.active.data,[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]):loop.uv=uv
    o.rotation_euler=(math.pi/4,0,0)
    c['asset_type']='painted alpha card, fixed to the approved oblique camera'
    return c


def painted_hero():
    import numpy as np
    path=ROOT/'BlenderStudio/textures/AngkorVisualPrototype/illustrated_explorer.png'
    image=bpy.data.images.load(str(path),check_existing=True)
    w,h=image.size
    pixels=np.empty(w*h*4,dtype=np.float32);image.pixels.foreach_get(pixels)
    alpha=pixels.reshape(h,w,4)[:,:,3]
    ys,xs=np.where(alpha>.85)
    assert len(xs) and alpha.min()==0, 'Hero must have genuine transparency.'
    x0,x1=max(0,int(xs.min())-3),min(w,int(xs.max())+4)
    y0,y1=max(0,int(ys.min())-3),min(h,int(ys.max())+4)
    height=1.25;width=height*(x1-x0)/(y1-y0)
    return painted_card('KIT / painted explorer idle',path,(x0/w,y0/h,x1/w,y1/h),width,height,-.02,.95)


def instance(source, name, location, collection, scale=1, yaw=0):
    o=bpy.data.objects.new(name,None);o.instance_type='COLLECTION';o.instance_collection=source
    collection.objects.link(o);o.location=location;o.scale=(scale,)*3;o.rotation_euler.z=yaw
    return o


def setup_scene(name, target, span, size):
    scene=bpy.data.scenes.new(name)
    scene.render.engine='BLENDER_EEVEE'
    scene.render.resolution_x,scene.render.resolution_y=size
    scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA'
    scene.render.image_settings.color_depth='8'
    scene.render.film_transparent=False
    scene.view_settings.view_transform='AgX'
    scene.view_settings.look='AgX - Medium High Contrast'
    world=bpy.data.worlds.new(name+' world');world.use_nodes=True
    world.node_tree.nodes['Background'].inputs['Color'].default_value=(.035,.065,.025,1)
    world.node_tree.nodes['Background'].inputs['Strength'].default_value=.55
    scene.world=world
    camera_data=bpy.data.cameras.new(name+' camera');camera_data.type='ORTHO';camera_data.ortho_scale=span
    camera_data.clip_end=300
    camera=bpy.data.objects.new(name+' camera',camera_data);scene.collection.objects.link(camera)
    camera.location=Vector(target)+Vector((0,-35,35));camera.rotation_euler=(math.pi/4,0,0);scene.camera=camera
    lights=col('Lighting / '+name,scene)
    for label,loc,power,size,color in [('warm soft key',(-5,-8,18),2800,9,(1,.85,.61)),('cool ambient fill',(10,8,17),1900,11,(.76,.87,1))]:
        data=bpy.data.lights.new(label,'AREA');data.energy=power;data.shape='DISK';data.size=size;data.color=color
        o=bpy.data.objects.new(label,data);lights.objects.link(o);o.location=loc
        o.rotation_euler=(-o.location).to_track_quat('-Z','Y').to_euler()
    # A restrained bloom is optional; material/geometry remain reusable without it.
    if hasattr(scene,'compositing_node_group'):
        tree=bpy.data.node_groups.new(name+' composite','CompositorNodeTree')
        scene.compositing_node_group=tree
        tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
        layer=tree.nodes.new('CompositorNodeRLayers');layer.scene=scene
        glow=tree.nodes.new('CompositorNodeGlare')
        glow.inputs['Type'].default_value='Fog Glow';glow.inputs['Quality'].default_value='High'
        glow.inputs['Strength'].default_value=.22
        if 'Threshold' in glow.inputs:glow.inputs['Threshold'].default_value=1.4
        output=tree.nodes.new('NodeGroupOutput')
        tree.links.new(layer.outputs['Image'],glow.inputs['Image']);tree.links.new(glow.outputs['Image'],output.inputs['Image'])
    return scene


def crop_layout():
    walk=set()
    for x in range(5,9):
        for y in range(0,8):walk.add((x,y))
    for x in range(1,5):
        for y in range(3,7):walk.add((x,y))
    for x in range(9,12):
        for y in range(2,6):walk.add((x,y))
    # wall between chambers, with deliberately readable connecting doorways
    walk -= {(4,3),(4,6),(9,2),(9,5)}
    dirt={(5,3),(6,3),(7,3),(8,3),(2,5),(3,5),(10,4),(11,4)}
    return walk,dirt


def build_crop(kit, preview):
    def world(x,y,z=0):return (x-6,(y-4)*PITCH,z)
    scene=setup_scene('01 / Cropped visual prototype',world(6,4.45),15.7,(1280,720) if preview else (1920,1080))
    board=col('Map / modular stone and earth',scene);decor=col('Map / jungle and architecture',scene);actors=col('Map / independent gameplay objects',scene)
    walk,dirt=crop_layout()
    boundary={(x,y) for x in range(0,14) for y in range(-1,9) if (x,y) not in walk and any((x+dx,y+dy) in walk for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])}
    # A common dark underlay fills grout; dense jungle frames the exterior.
    box('dark jungle ground',world(6,4,-.22),(23,25,.2),M['leaf_dark'],decor,0)
    for x,y in sorted(walk|boundary):
        seed=x*97+y*23
        o=instance(kit['floors'][seed%len(kit['floors'])],f'Floor [{x},{y}]',world(x,y),board)
        o['grid_x'],o['grid_y']=x,y
        if (x,y) in boundary:
            instance(kit['walls'][seed%3],f'Wall [{x},{y}]',world(x,y),board)
        if (x,y) in dirt:
            instance(kit['dirt'][seed%3],f'Diggable earth [{x},{y}]',world(x,y),actors)
    instance(kit['gem'],'Red diamond / first objective',world(6,4),actors)
    instance(kit['pad'],'Entrance pad / proposal',world(6,1),actors)
    instance(kit['hero'],'Explorer / illustrated idle',world(6,1,.10),actors,1.12,0)
    instance(kit['arch'],'Carved arch / corridor landmark',world(6.5,7.1),decor)
    for x,y in [(4.6,1.9),(8.4,1.9),(4.5,6.7),(8.5,6.7)]:
        instance(kit['torch'],f'Torch {x},{y}',world(x,y),decor)
    rng=random.Random(404)
    # Broad-leaf forms along the outer rooms, never in the traversable cells.
    for x in range(-2,16):
        for y in range(-2,11):
            if (x,y) in walk or (x,y) in boundary:continue
            near=min(abs(x-wx)+abs(y-wy) for wx,wy in walk)
            if near>4:continue
            if rng.random()<.80:
                source=kit['plants'][(x*17+y)%len(kit['plants'])]
                pos=world(x+rng.uniform(-.2,.2),y+rng.uniform(-.18,.18),-.05)
                painted=source.get('asset_type') is not None
                plant_obj=instance(source,f'Jungle cluster {x},{y}',pos,decor,rng.uniform(.85,1.15) if painted else rng.uniform(.6,1.0),0 if painted else rng.uniform(0,math.tau))
                if painted and rng.random()<.5:plant_obj.scale.x*=-1
    # Root/vine detail is contained in the foliage cards and arch meshes.
    # Avoid isolated upright stems that read as floating props at overview scale.
    scene['logical_crop']='13 columns; 8 rows plus framing; square projected ground pitch'
    scene['scope']='Art prototype; no runtime installation or completed game claim'
    scene.view_layers[0].update()
    pts=[world_to_camera_view(scene,scene.camera,Vector(p)) for p in [(0,0,0),(1,0,0),(0,PITCH,0)]]
    dx=(pts[1].x-pts[0].x)*scene.render.resolution_x;dy=(pts[2].y-pts[0].y)*scene.render.resolution_y
    assert abs(dx/dy-1)<.0001
    # The crop has a deliberate dirt barrier before its single red objective.
    def flood(dig):
        seen={(6,1)};q=deque(seen)
        while q:
            x,y=q.popleft()
            for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
                p=x+dx,y+dy
                if p in seen or p not in walk or (p in dirt and not dig):continue
                seen.add(p);q.append(p)
        return seen
    assert (6,4) not in flood(False) and (6,4) in flood(True)
    assert flood(True)==walk
    return scene,{'walkable_cells':len(walk),'dirt_cells':len(dirt),'red_diamond':[6,4],'spawn':[6,1],
                  'connected':True,'red_requires_digging':True,'projection_ratio':dx/dy,
                  'walkable_xy':sorted(walk),'dirt_xy':sorted(dirt)}


def render(scene,filename,size=None):
    if size:scene.render.resolution_x,scene.render.resolution_y=size
    scene.render.filepath=str(OUT/filename)
    bpy.ops.render.render(write_still=True,scene=scene.name)
    print('RENDERED',filename,flush=True)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--replace',action='store_true');parser.add_argument('--preview',action='store_true')
    args=parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    if BLEND.exists() and not args.replace:raise SystemExit('Source exists; preserve manual edits before using --replace.')
    bpy.ops.wm.read_factory_settings(use_empty=True)
    OUT.mkdir(parents=True,exist_ok=True)
    materials()
    kit={'floors':[make_floor(i) for i in range(6)],'walls':[make_wall(i) for i in range(3)],
         'dirt':[make_dirt(i) for i in range(3)],'gem':make_gem(),'torch':make_torch(),
         'pad':make_pad(),'arch':make_arch(),'hero':make_explorer(),'plants':[]}
    for i in range(4):
        c=col(f'KIT / jungle plant {i}');plant(c,140+i,fern=i==3);kit['plants'].append(c)
    foliage=ROOT/'BlenderStudio/textures/AngkorVisualPrototype/painted_foliage_atlas.png'
    if foliage.exists():
        kit['modeled_plants']=kit['plants'];kit['plants']=[]
        for i,(u,v) in enumerate([(0,.5),(.5,.5),(0,0),(.5,0)]):
            kit['plants'].append(painted_card(f'KIT / painted jungle {i}',foliage,(u+.004,v+.004,u+.496,v+.496),2.1,2.1,-.62,.68))
    if (ROOT/'BlenderStudio/textures/AngkorVisualPrototype/illustrated_explorer.png').exists():
        kit['modeled_hero']=kit['hero'];kit['hero']=painted_hero()
    scene,manifest=build_crop(kit,args.preview)
    library=bpy.data.scenes.new('02 / Reusable kit library')
    for value in kit.values():
        for c in (value if isinstance(value,list) else [value]):library.collection.children.link(c)
    library['note']='Source collections overlap at origin by design. Isolate a collection to edit its mesh/materials. Map uses linked collection instances.'
    bpy.context.window.scene=scene
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                area.spaces.active.region_3d.view_perspective='CAMERA';area.spaces.active.shading.color_type='MATERIAL'
    manifest['collections']={k:[c.name for c in v] if isinstance(v,list) else v.name for k,v in kit.items()}
    manifest['status']='visual prototype under review; not full map or Unity integration'
    (OUT/'prototype_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND))
    if args.preview:render(scene,'crop_working.png')
    else:
        render(scene,'angkor_crop_1920.png',(1920,1080))
        render(scene,'angkor_crop_1280.png',(1280,720))
    print('PROTOTYPE_COMPLETE',len(bpy.data.objects),'objects',flush=True)


if __name__=='__main__':main()
