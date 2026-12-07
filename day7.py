m = {}


def parse_point(text):
    x, y = text.split(',')
    return int(x.strip()), int(y.strip())


with open("input1.txt") as f:
    pending = [line.strip() for line in f if line.strip()]

while pending:
    remaining = []
    resolved_any = False

    for line in pending:
        node, definition = line.split(' is ', 1)

        if definition.startswith('at '):
            m[node] = parse_point(definition[3:])
        elif 'between' in definition:
            x, y = definition.split('between', 1)[1].split('and')
            x, y = x.strip(), y.strip()
            if x not in m or y not in m:
                remaining.append(line)
                continue
            m[node] = ((m[x][0] + m[y][0]) / 2, (m[x][1] + m[y][1]) / 2)
        else:
            delta, reference = definition.split(' from ', 1)
            dx, dy = parse_point(delta)
            reference = reference.strip()
            if reference not in m:
                remaining.append(line)
                continue
            m[node] = (m[reference][0] + dx, m[reference][1] + dy)
       
        #print(m[node])
        resolved_any = True

    if not resolved_any:
        #print(f"Could not resolve definitions: {remaining}")
        break

    pending = remaining

shovel_x, shovel_y = m['SHOVEL']
print(f"SHOVEL: {shovel_x:g},{shovel_y:g}")
