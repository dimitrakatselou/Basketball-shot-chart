import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
def draw_court(ax=None, color="black",lw=2):
  if ax is None:
    ax=plt.gca()
    ax.plot([-25,-25,25,25,-25],[0,47,47,0,0],color=color,lw=lw)
    hoop=plt.Circle((0,5.25), radius=0.75, linewidth=lw, color=color, fill=False)
    ax.add_patch(hoop)
    ax.plot([-3,3], [4,4], color=color, lw=lw)
    ft_circle=plt.Circle((0,19), radius=6, linewidth=lw, color=color, fill=False)
    ax.add_patch(ft_circle)
    arc=plt.Circle((0,5.25), radius=23.75, linewidth=lw, color=color, fill=False)
    ax.add_patch(arc)
    return ax 
df=pd.read_csv("data/shots.csv")
made=df[df["made"]==1]
missed=df[df["made"]==0]
plt.figure(figsize=(8,12))
ax=plt.gca()
draw_court(ax)
plt.scatter(made["x"], missed["y"], s=60, market="o", label="Made")
plt.scatter(missed["x"], missed["y"], s=60, market="x", label="Missed")
plt.title("Shot Chart")
plt.legend()
plt.xlim(-25,25)
plt.ylim(0,47)
plt.gca().set_aspect("equal")
plt.show()
