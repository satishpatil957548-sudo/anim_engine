import re

def parse_svg_path(d):
    tokens = re.findall(r'[A-Za-z]|-?\d+\.?\d*', d)
    i = 0
    points = []
    cx = cy = 0.0
    sx = sy = 0.0  # start of subpath
    last_c2 = None

    def num():
        nonlocal i
        v = float(tokens[i])
        i += 1
        return v

    while i < len(tokens):
        cmd = tokens[i]
        i += 1

        if cmd == 'M':
            x, y = num(), num()
            cx, cy = x, y
            sx, sy = x, y
            last_c2 = None

        elif cmd == 'L':
            x, y = num(), num()
            points.append([cx,cy])
            points.append([cx,cy])
            points.append([x,y])
            points.append([x,y])
            cx, cy = x, y
            last_c2 = None

        elif cmd == 'H':
            x = num()
            points.append([cx,cy])
            points.append([cx,cy])
            cx = x
            points.append([cx,cy])
            points.append([cx,cy])
            last_c2 = None

        elif cmd == 'V':
            y = num()
            points.append([cx,cy])
            points.append([cx,cy])
            cy = y
            points.append([cx,cy])
            points.append([cx,cy])
            last_c2 = None

        elif cmd == 'C':
            x1, y1 = num(), num()
            x2, y2 = num(), num()
            x, y = num(), num()
            points.append([cx,cy])
            points.append([x1,y1])
            points.append([x2,y2])
            points.append([x,y])
            cx, cy = x, y
            last_c2 = (x2, y2)

        elif cmd == 'S':
            x2, y2 = num(), num()
            x, y = num(), num()

            if last_c2:
                rx = 2 * cx - last_c2[0]
                ry = 2 * cy - last_c2[1]
            else:
                rx, ry = cx, cy
            points.append([cx,cy])
            points.append([rx,ry])
            points.append([x2,y2])
            points.append([x,y])
            cx, cy = x, y
            last_c2 = (x2, y2)

        elif cmd == 'Z':
            #cmds.append(('Z',))
            cx, cy = sx, sy
            last_c2 = None

        else:
            raise ValueError(f"Unsupported command: {cmd}")

    return points