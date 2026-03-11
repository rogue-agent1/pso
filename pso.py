#!/usr/bin/env python3
"""Particle swarm optimization."""
import sys, random, math
random.seed(42)
def sphere(x): return sum(xi**2 for xi in x)
dim=int(sys.argv[1]) if len(sys.argv)>1 else 5; n_particles=30
class P:
    def __init__(self):
        self.x=[random.uniform(-10,10) for _ in range(dim)]
        self.v=[random.uniform(-1,1) for _ in range(dim)]
        self.best_x=self.x[:]; self.best_f=sphere(self.x)
particles=[P() for _ in range(n_particles)]
gbest=min(particles,key=lambda p:p.best_f); gbest_x,gbest_f=gbest.best_x[:],gbest.best_f
w,c1,c2=0.7,1.5,1.5
for t in range(200):
    for p in particles:
        for i in range(dim):
            r1,r2=random.random(),random.random()
            p.v[i]=w*p.v[i]+c1*r1*(p.best_x[i]-p.x[i])+c2*r2*(gbest_x[i]-p.x[i])
            p.x[i]+=p.v[i]
        f=sphere(p.x)
        if f<p.best_f: p.best_x,p.best_f=p.x[:],f
        if f<gbest_f: gbest_x,gbest_f=p.x[:],f
    if t%40==0: print(f"Iter {t}: best={gbest_f:.6f}")
print(f"\nOptimum: {gbest_f:.8f}")
