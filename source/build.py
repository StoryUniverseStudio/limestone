"""Rebuilds Limestone.blend.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py
"""
import bpy, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE))
MATERIALS = [('Limestone', (.285, .288, .275), .60), ('Fresh limestone', (.205, .220, .232), .08), ('Buff limestone', (.345, .295, .215), .9)]   # name, colour, how weathered


def make(name,T=None):   # short names for adding nodes, in a new material or in a node group
    m=None
    if T is None: m=bpy.data.materials.new(name); T=m.node_tree
    N=T.nodes; L=T.links.new; b=N.get('Principled BSDF'); x=[0]
    class K: pass
    k=K(); k.m,k.b,k.L,k.N=m,b,L,N
    def n(t,**kw):
        q=N.new(('' if t.startswith('NodeGroup') else 'ShaderNode')+t); x[0]+=1; q.location=(-2400+(x[0]%8)*240,500-(x[0]//8)*330)
        for a,v in kw.items(): setattr(q,a,v)
        return q
    def put(v,s):
        if isinstance(v,(int,float)): s.default_value=v
        elif isinstance(v,tuple): s.default_value=(*v,1) if len(s.default_value)==4 else v
        else: L(v,s)
    def math(op,*a,clamp=False):
        q=n('Math',operation=op,use_clamp=clamp); [put(v,q.inputs[i]) for i,v in enumerate(a)]; return q.outputs[0]
    def rng(v,a,c,d,e): q=n('MapRange'); [put(w,q.inputs[i]) for i,w in enumerate((v,a,c,d,e))]; return q.outputs[0]
    def mix(f,a,c,mode='MIX'): q=n('Mix',data_type='RGBA',blend_type=mode); put(f,q.inputs[0]); put(a,q.inputs[6]); put(c,q.inputs[7]); return q.outputs[2]
    def att(a): q=n('Attribute',attribute_name=a); return q.outputs[2]
    def noise(v,sc,det=4,r=.6): q=n('TexNoise'); put(v,q.inputs['Vector']); q.inputs['Scale'].default_value=sc; q.inputs['Detail'].default_value=det; q.inputs['Roughness'].default_value=r; return q.outputs[0]
    def mp(v,rot,sc): q=n('Mapping'); put(v,q.inputs[0]); q.inputs[2].default_value=(0,0,rot); q.inputs[3].default_value=sc; return q.outputs[0]
    def hsv(c,s,v): q=n('HueSaturation'); q.inputs['Saturation'].default_value=s; q.inputs['Value'].default_value=v; put(c,q.inputs['Color']); return q.outputs[0]
    def bump(h,dist,st=1.,nrm=None):
        q=n('Bump'); q.inputs['Strength'].default_value=st; q.inputs['Distance'].default_value=dist; put(h,q.inputs['Height'])
        if nrm is not None: L(nrm,q.inputs['Normal'])
        return q.outputs[0]
    k.n,k.put,k.math,k.rng,k.mix,k.att,k.noise,k.mp,k.hsv,k.bump=n,put,math,rng,mix,att,noise,mp,hsv,bump
    k.ob=n('TexCoord').outputs['Object']; k.uv=n('UVMap',uv_map='UVMap').outputs[0]; return k


def limestone(name,colour,old):
    k=make(name); M=k.math; mul=lambda a,*r:mul(M('MULTIPLY',a,r[0]),*r[1:]) if r else a; add=lambda a,*r:add(M('ADD',a,r[0]),*r[1:]) if r else a; sub=lambda *a:M('SUBTRACT',*a); tint=lambda c,t:k.mix(1.,c,t,'MULTIPLY')
    q=k.n('RGB',label='Stone colour',name='Stone colour'); q.outputs[0].default_value=(*colour,1); d=q.outputs[0]; own=k.n('ObjectInfo').outputs['Random']; o=k.n('CombineXYZ'); k.put(mul(own,41.),o.inputs[0]); k.put(mul(own,67.),o.inputs[1]); k.put(mul(own,23.),o.inputs[2])
    def moved(v): a=k.n('VectorMath',operation='ADD'); k.put(v,a.inputs[0]); k.put(o.outputs[0],a.inputs[1]); return a.outputs[0]
    p=moved(k.uv); b=moved(k.ob); bed=k.att('bed'); side=sub(1.,bed); tone=k.math('FRACT',mul(own,13.7))   # every block came from a slightly different bed
    broad=k.noise(b,4.2,5,.6); blot=k.noise(b,17,6,.68); grain=k.noise(p,420,4,.7); crumb=k.noise(p,130,5,.7)
    wave=k.n('VectorMath',operation='MULTIPLY_ADD'); w=k.n('TexNoise'); k.put(p,w.inputs['Vector']); w.inputs['Scale'].default_value=6; k.put(w.outputs['Color'],wave.inputs[0]); k.put((0,.012,0),wave.inputs[1]); k.put(p,wave.inputs[2]); beds=k.noise(k.mp(wave.outputs[0],0,(1.6,62,1)),1,5,.62); thin=k.noise(k.mp(wave.outputs[0],0,(5,330,1)),1,3,.6)   # thin beds, seen on the split sides
    c=k.mix(k.rng(tone,0,1,0.,1.),tint(d,(.80,.82,.86)),tint(d,(1.16,1.13,1.06))); c=k.mix(k.rng(broad,.33,.67,0.,.55),c,tint(c,(.76,.78,.82))); c=k.mix(mul(k.rng(beds,.36,.64,0.,.60),side),c,tint(c,(.68,.68,.68))); c=k.mix(mul(k.rng(thin,.45,.70,0.,.38),side),c,tint(c,(1.35,1.32,1.25)))
    c=k.mix(k.rng(crumb,.34,.66,.42,0.),c,tint(c,(.64,.64,.64))); c=k.mix(k.rng(grain,.55,.75,0.,.35),c,tint(c,(1.4,1.38,1.33)))
    bits=k.n('TexVoronoi',feature='F1'); ang=k.noise(p,14,1); k.put(k.mp(wave.outputs[0],.35,(75,210,1)),bits.inputs['Vector']); s=k.n('SeparateColor'); k.put(bits.outputs['Color'],s.inputs[0]); frag=mul(k.rng(bits.outputs['Distance'],.18,.34,1.,0.),M('GREATER_THAN',s.outputs[0],.80)); c=k.mix(mul(frag,.42),c,tint(d,(1.42,1.40,1.33)))   # broken shell, all through the rock
    film=mul(k.rng(add(blot,mul(sub(tone,.5),.18)),.36,.66,0.,1.),old); c=k.mix(mul(film,.62),c,tint(d,(1.13,.94,.68))); rust=mul(k.rng(k.noise(b,8.5,7,.7),.60,.74,0.,.65),old); c=k.mix(rust,c,tint(d,(.98,.60,.30)))   # weathered buff, with a little iron stain
    c=k.mix(mul(k.att('shell'),.35),c,tint(d,(1.20,1.17,1.08))); c=k.mix(mul(k.att('wear'),.5),c,tint(d,(1.30,1.29,1.25))); c=k.mix(mul(k.att('cavity'),.72),c,tint(d,(.30,.28,.25))); c=k.mix(mul(k.att('grime'),k.rng(blot,.3,.7,.25,1.),.75),c,(.14,.11,.08)); c=k.mix(mul(k.att('damp'),.6),c,tint(c,(.42,.42,.42)))
    s=M('MINIMUM',k.att('soot'),1.); ow=tint(c,(.46,.40,.33)); c=k.mix(k.rng(s,0.,.5,0.,.92),c,ow); c=k.mix(k.rng(s,.35,1.,0.,.93),c,k.mix(.35,(.015,.014,.013),tint(c,(.10,.095,.09))))
    k.L(c,k.b.inputs['Base Color']); k.put(k.rng(add(mul(grain,.5),mul(k.att('damp'),-.7)),-.4,.6,.45,.93),k.b.inputs['Roughness']); k.b.inputs['Specular IOR Level'].default_value=.32
    n=k.bump(add(mul(beds,side,.8),mul(crumb,.45)),.0024,.8); n=k.bump(add(grain,mul(frag,.7),mul(thin,side,.5)),.00055,.9,n); k.L(n,k.b.inputs['Normal']); k.m.diffuse_color=(*colour,1); return k.m


def save(name):
    for m in bpy.data.materials: m.asset_mark(); m.use_fake_user = True
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


bpy.ops.wm.read_factory_settings(use_empty=True)
for a in MATERIALS: limestone(*a)
save('Limestone'); print('MADE Limestone', [m.name for m in bpy.data.materials], len(bpy.data.images), 'images')
