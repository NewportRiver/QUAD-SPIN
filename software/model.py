# SPDX-License-Identifier: GPL-3.0-or-later
def route(local, master, selected=(), group=False):
    if len(local)!=4 or any(i not in range(4) for i in selected):
        raise ValueError("invalid deck")
    return tuple(v+(master if group and i in selected else 0) for i,v in enumerate(local))

def midi_relative(delta):
    out=[]
    while delta:
        step=max(-63,min(63,delta))
        out.append(step%128)
        delta-=step
    return out
