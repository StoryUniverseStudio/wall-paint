"""Rebuilds Wall paint.blend. Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

The materials use no pictures. Change the settings in LOOKS. Don't edit the .blend file by hand.
"""
import bpy, os
NAME = 'Wall paint'
#        name: colour, shine, how rough the wall under it is
LOOKS = {'Cream wall paint': ((.720, .650, .500), .45, 0.),
         'White wall paint': ((.760, .755, .730), .45, 0.),
         'Pale blue wall paint': ((.480, .580, .660), .45, 0.),
         'Pale yellow wall paint': ((.760, .660, .380), .45, 0.),
         'Cream painted block': ((.720, .650, .500), .50, 1.),
         'White painted block': ((.760, .755, .730), .50, 1.),
         'Pale blue painted block': ((.480, .580, .660), .50, 1.),
         'Pale yellow painted block': ((.760, .660, .380), .50, 1.)}
ATTRIBUTES = ('wear', 'cavity', 'grime')
SIZES = ()
SETTINGS = (('Colour', 'Color', (.72, .65, .5, 1)), ('Shine', 'Float', .45), ('Block', 'Float', 0.), ('Scuffs', 'Float', .3), ('Dirt', 'Float', .25), ('Tape marks', 'Float', .15))


class Shade:   # short names for shader nodes
    def __init__(self, t): self.t, self.n = t, 0
    def N(self, kind, **k):
        n = self.t.nodes.new(kind); n.location = ((self.n % 14) * 190, -(self.n // 14) * 330); self.n += 1; [setattr(n, a, b) for a, b in k.items()]; return n
    def put(self, v, s): self.t.links.new(v, s) if hasattr(v, 'links') else setattr(s, 'default_value', v)
    def m(self, op, *a, clamp=False):
        n = self.N('ShaderNodeMath', operation=op, use_clamp=clamp); [self.put(v, n.inputs[i]) for i, v in enumerate(a)]; return n.outputs[0]
    def add(self, *a): return a[0] if len(a) == 1 else self.m('ADD', a[0], self.add(*a[1:]))
    def mul(self, *a): return a[0] if len(a) == 1 else self.m('MULTIPLY', a[0], self.mul(*a[1:]))
    def cl(self, v): return self.m('ADD', v, 0., clamp=True)
    def ramp(self, v, a, b, lo=0., hi=1.): n = self.N('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); [self.put(x, n.inputs[i]) for i, x in enumerate((v, a, b, lo, hi))]; return n.outputs[0]
    def at(self, p, scale): n = self.N('ShaderNodeVectorMath', operation='MULTIPLY'); self.put(p, n.inputs[0]); n.inputs[1].default_value = scale if isinstance(scale, tuple) else (scale,) * 3; return n.outputs[0]
    def noise(self, p, scale, detail=3., rough=.55): n = self.N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; self.put(self.at(p, scale), n.inputs['Vector']); return n.outputs[0]
    def cells(self, p, scale, feature='F1'): n = self.N('ShaderNodeTexVoronoi', feature=feature); n.inputs['Scale'].default_value = 1.; self.put(self.at(p, scale), n.inputs['Vector']); return n
    def mix(self, f, a, b, kind='MIX'):
        n = self.N('ShaderNodeMix', data_type='RGBA', blend_type=kind); self.put(f, n.inputs[0]); c = [s for s in n.inputs if s.type == 'RGBA']; [self.put(v if hasattr(v, 'links') else (*v, 1.), s) for v, s in zip((a, b), c)]; return next(o for o in n.outputs if o.type == 'RGBA')


def group():
    g = bpy.data.node_groups.new(NAME, 'ShaderNodeTree'); I = g.interface
    for n, t, d in SETTINGS:
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t); s.default_value = d
        if t == 'Float' and isinstance(d, float) and d <= 1 and n not in SIZES: s.min_value, s.max_value, s.subtype = 0., 1., 'FACTOR'
        if n in SIZES: s.subtype = 'DISTANCE'; s.min_value = .0001
    for n, t in (('Colour', 'Color'), ('Roughness', 'Float'), ('Normal', 'Vector')): I.new_socket(n, in_out='OUTPUT', socket_type='NodeSocket' + t)
    q = Shade(g); gi = q.N('NodeGroupInput').outputs; out = q.N('NodeGroupOutput'); at = {a: q.N('ShaderNodeAttribute', attribute_name=a).outputs['Fac'] for a in ATTRIBUTES}
    uv = q.N('ShaderNodeUVMap', uv_map='UVMap').outputs[0]; ob = q.N('ShaderNodeObjectInfo').outputs['Random']; off = q.N('ShaderNodeVectorMath', operation='SCALE'); off.inputs[0].default_value = (13.7, 5.9, 3.1); q.put(ob, off.inputs['Scale']); j = q.N('ShaderNodeVectorMath', operation='ADD'); q.put(uv, j.inputs[0]); q.put(off.outputs[0], j.inputs[1]); p = j.outputs[0]
    part = lambda a, b: q.mul(q.add(a, -.5), b); mid, fine, wide = q.noise(p, 90., 4., .6), q.noise(p, 700., 3.), q.noise(p, 12., 3.)
    # the wall under the paint: pressed grit and open pores, softened by several coats
    big, mid, fine = q.noise(p, 1.3, 3.), q.noise(p, 26., 4., .6), q.noise(p, 420., 3., .6); grit = q.noise(p, 190., 4., .65); pore = q.mul(q.ramp(q.cells(p, 105.).outputs['Distance'], .30, .12), q.ramp(q.noise(p, 40., 2.), .46, .58)); pore2 = q.mul(q.ramp(q.cells(p, 260.).outputs['Distance'], .28, .10), q.ramp(q.noise(p, 70., 2.), .48, .60))
    roller = q.noise(p, 900., 2.); high = q.add(q.mul(gi['Block'], q.add(q.mul(grit, .0019), q.mul(mid, .0011), q.mul(pore, -.0016), q.mul(pore2, -.0007))), q.mul(roller, .00013), q.mul(fine, .00012), q.mul(mid, .0003))
    dark = q.mul(q.add(q.mul(pore, .32), q.mul(pore2, .22)), gi['Block']); col = q.mix(q.cl(q.mul(part(big, 1.), .30)), gi['Colour'], q.mix(.5, gi['Colour'], (.45, .40, .30))); col = q.mix(q.cl(dark), col, q.mix(.65, gi['Colour'], (.03, .025, .02)))
    # scuffs from shoes and furniture, and paler squares where tape was pulled off
    streak = q.mul(q.ramp(q.noise(p, (5., 90., 1.), 2.), .66, .72), q.ramp(q.noise(p, 3.1, 2.), .56, .68)); col = q.mix(q.mul(streak, gi['Scuffs'], .55), col, (.10, .09, .08)); cell = q.cells(p, 2.4); near = q.N('ShaderNodeVectorMath', operation='SUBTRACT'); q.put(q.at(p, 2.4), near.inputs[0]); q.put(cell.outputs['Position'], near.inputs[1]); nx = q.N('ShaderNodeSeparateXYZ'); q.put(near.outputs[0], nx.inputs[0]); half = lambda v, a: q.m('LESS_THAN', q.m('ABSOLUTE', v), a); f = q.N('ShaderNodeSeparateColor'); q.put(cell.outputs['Color'], f.inputs[0]); tape = q.mul(half(nx.outputs[0], .030), half(nx.outputs[1], .045), q.m('GREATER_THAN', f.outputs[0], .80), q.ramp(mid, .35, .5)); col = q.mix(q.mul(tape, gi['Tape marks'], .8), col, (.86, .84, .78))
    dirt = q.cl(q.mul(gi['Dirt'], q.add(q.mul(at['cavity'], .7), q.mul(at['grime'], q.ramp(mid, .3, .7)), q.mul(q.ramp(big, .55, .75), .25)))); col = q.mix(dirt, col, (.20, .165, .11)); col = q.mix(q.mul(at['wear'], q.ramp(fine, .45, .65), .35), col, (.85, .83, .78)); rough = q.cl(q.add(.80, q.mul(gi['Shine'], -.65), part(mid, .10), q.mul(dirt, .2), q.mul(streak, .1)))
    n = q.N('ShaderNodeBump'); n.inputs['Strength'].default_value = 1.; n.inputs['Distance'].default_value = 1.; q.put(high, n.inputs['Height'])
    for i, s in enumerate((col, rough, n.outputs[0])): q.put(s, out.inputs[i])
    return g


def vec(q, v): n = q.N('ShaderNodeCombineColor'); [q.put(v, n.inputs[i]) for i in range(3)]; return n.outputs[0]


def build():
    g = group()
    for name, vals in LOOKS.items():
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; bs = t.nodes['Principled BSDF']; n = t.nodes.new('ShaderNodeGroup'); n.node_tree = g; n.name = n.label = NAME; n.location = (-320, 200); m.diffuse_color = (*vals[0], 1)
        for s, w in zip(n.inputs, vals): s.default_value = (*w, 1) if isinstance(w, tuple) else w
        for s, d in zip(n.outputs, ('Base Color', 'Roughness', 'Normal')): t.links.new(s, bs.inputs[d])
        m.asset_mark(); m.use_fake_user = True


if __name__ == '__main__':
    HERE = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); build(); bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.environ.get('OUT', os.path.dirname(HERE)), NAME + '.blend'), compress=True)
