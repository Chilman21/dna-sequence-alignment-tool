def color_alignment(seq1, seq2):
    line =""
    for a, b in zip(seq1, seq2):
        if a == b:
            line += f"<span style='color:green'>{a}</span>"
        elif a == "-" or b == "-":
            line +=f"<span style='color:orange'>{a}</span>"
        else:
            line += f"<span style='color:red'>{a}</span>"
    return line        