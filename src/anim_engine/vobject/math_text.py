import tempfile
import re
import subprocess
import os
from .vobject import Vobject
from ..utils.svg_parser import parse_svg_path
import xml.etree.ElementTree as ET
from .vgroup import Vgroup
import numpy as np
class MathText(Vgroup):
    def __init__(self, latex_code, **kwargs):
        super().__init__()
        self.kwargs = kwargs
        self.latex_code = latex_code
        self.set_paths()
    
    def set_paths(self):
        latex_template = rf"""
\documentclass[preview]{{standalone}}
\usepackage{{amsmath}}
\usepackage{{amssymb}}
\usepackage{{amsfonts}}
\usepackage{{mathtools}}
\usepackage{{bm}}
\begin{{document}}
{self.latex_code}
\end{{document}}"""
        with tempfile.TemporaryDirectory() as tmp:
            tex_file = os.path.join(tmp, "eq.tex")
            # write latex
            with open(tex_file, "w") as f:
                f.write(latex_template)
    # compile latex → dvi
            subprocess.run(
        ["latex", "eq.tex"],
        cwd=tmp,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True)
    # convert dvi → svg
            subprocess.run(
        ["dvisvgm", "--no-merge", "--no-styles", "eq.dvi", "-o", "eq.svg"],
        cwd=tmp,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=True)
            svg_path = os.path.join(tmp, "eq.svg")
            self.make_vobj_from_svg(svg_path)
    def make_vobj_from_svg(self,svg):
        ns = {'svg': 'http://www.w3.org/2000/svg'}
        tree = ET.parse(svg)
        root = tree.getroot()
        defs = root.find("svg:defs",ns)
        fonts = defs.findall("svg:font", ns)
        gs = root.findall("svg:g", ns)
        font_dic = {}
        for font in fonts:
            glyph_dic = {}
            for glyph in font.findall("svg:glyph",ns):
                glyph_dic[glyph.get("unicode")] = glyph
            font_dic[font.get("id")] = glyph_dic
                
        for g in gs:
            for child in g:
                tag = child.tag.split("}")[-1]
                if tag == "text":
                    glyph = font_dic[child.get("font-family")][child.text]
                    vobj = Vobject(**self.kwargs)
                    vobj.unicode = glyph.get("unicode")
                    points = parse_svg_path(glyph.get("d"))
                    vobj.points = np.asarray(points)
                    sf = float(child.get("font-size"))/1000
                    vobj.scale(sf,sf)
                    vobj.position = [float(child.get("x")), -float(child.get("y"))]
                    vobj.translate(*vobj.position)
                    self.vobjects.append(vobj)
                    
                elif tag == "rect":
                    x = float(child.get("x"))
                    y = -float(child.get("y"))
                    vobj = Vobject(**self.kwargs)
                    height= -float(child.get("height"))
                    width = float(child.get("width"))
                    points = [[x,y],
                    [x + width, y],
                    [x + width, y + height],
                    [x, y + height],
                    [x, y]]
                    vobj.add_points_as_polyline(points)
                    self.vobjects.append(vobj)
                    