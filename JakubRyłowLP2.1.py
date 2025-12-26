#!/usr/bin/env python
# coding: utf-8

# In[3]:


import sympy
import numpy
import math
from sympy.utilities.lambdify import lambdify
import matplotlib.pyplot as plt


# In[4]:


plt.rc('figure', figsize = (16,9))
plt.rc('font', size = 15)


# In[5]:


x = sympy.Function('x')
k = sympy.symbols('k')
t = sympy.symbols('t')


# Niech $x(t)$ będzie równaniem opisującym temperaturę ciała osoby zamordowanej. $t$ —  zmienna czasu. To równanie ma poniższą postać

# In[6]:


eq1 = sympy.Eq(sympy.Derivative(x(t),t),
-k*(x(t)-21));
eq1


# $k$ — stała dodatnia. Niech $x(0)$ oznacza temperaturę ciała osoby zamordowanej w "chwili zero''— liczymy od godziny 20.20. Sprawdzę jakim momencie ciało miało temperaturę $36.6^{\circ}C$.

# In[27]:


sympy.dsolve(eq1)


# In[26]:


sol1 = sympy.dsolve(eq1, ics = {x(0):32.6})
sol2 = sympy.dsolve(eq1, ics = {x(60):31.4})


# In[24]:


sol1


# In[25]:


sol2


# Wyliczę stałą $k$ i podstawię ją do powyższego równania

# In[28]:


q = sympy.solve(sympy.Eq(sol1, sol2), k)


# In[29]:


q[0]


# In[31]:


sol = sol1.subs(k, q[0]) 
sol


# In[32]:


sol.rhs.subs(t,-195) #ponieważ od 17.05 do 20.20 upłynęło 195 minut 


# Widzimy, że o 17.05 ciało miało temperaturę $37.54>36.6$. Dedukujemy stąd, że ofiara jeszcze wtedy musiała żyć, stąd podejrzany nie może mieć alibi.

# In[ ]:




