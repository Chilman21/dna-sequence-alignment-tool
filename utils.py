def read_fasta(file):
    lines = file.read().ode("utf-8").split("\n")
    sequence = "".join([line for line in lines if not line.startswith(">")])
    return sequence.strip()



