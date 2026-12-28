#From the paper of GRAVITY collaboration
import math as m

G = 4*m.pi**2
theta = 0.125072 #arcseconds (125.072 mas)
d = 8179 #pc
a = theta * d #AU, because arcseconds x parsecs = AU
T = 16 #years
M = (a**3)/(T**2)

print(M) #4181585.1337360134 solar masses
