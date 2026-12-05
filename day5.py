with open("input1.txt") as f:
    m = [line.strip() for line in f]

current_values = {"0"}
all_values = {0}

while current_values:
    next_values = set()

    for value in current_values:
        for line in m:
            for button in line.split():
                val = value

                if button[1] == '*': # [*A]
                    new = int(val) * int(button[2:-1])
                    if new <= 9999:
                        val = str(new)
                elif button[1] == '/': # [/A]
                    val = str(int(val) // int(button[2:-1]))
                elif button[2] == '-': # [A->B]
                    source, replacement = button[1:-1].split('->')
                    val = str(int(val.replace(source, replacement)))
                elif button[1] == 'o': # [oct]
                    val = str(int(oct(int(val))[2:]))
                elif button[1] == 'b': # [bksp]
                    val = val[:-1] if len(val) > 1 else '0'
                else: # [A]
                    if val == '0':
                        val = button[1]
                    else:
                        val += button[1]

                if len(val) > 4:
                    val = value
                if int(val) not in all_values:
                    next_values.add(val)

    current_values = next_values
    all_values.update(int(value) for value in next_values)

print(sum(all_values))
