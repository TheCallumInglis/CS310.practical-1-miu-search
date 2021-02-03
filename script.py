# -*- coding: utf-8 -*-

# Part 1
# nextStates("MI")     → ["MIU","MII"]
# nextStates("MIU")    → ["MIUIU"]
# nextStates("MUI")    → ["MUIU","MUIUI"]
# nextStates("MIIII")  → ["MIIIIU","MIIIIIIII","MUI","MIU"]
# nextStates("MUUII")  → ["MUUIIU","MUUIIUUII","MII"]
# nextStates("MUUUI")  → ["MUUUIU","MUUUIUUUI","MUI"]

# Part 2
# extendPath(["MI","MII"]) → [["MI","MII","MIIU"], ["MI","MII","MIIII"]]

def addNextState(states, state):
    if state not in states:
        states.append(state)

def nextStates(s):
    states = []
    
    if not type(s) == str:
        return states
    
    if len(s) <= 1:
        return states
    
    # Rule 1: End in I, Add U on end
    if (s[len(s) - 1]) == "I":
        addNextState(states, s + "U")
    
    # Rule 2: Start with M, can double the remainder
    if (s[0] == "M"):
        addNextState(states, s + s[1:])
    
    # Rule 3: III can be replaced with U
    for c in range(0, len(s) - 2):
        if "III" == s[c:c+3]:
            addNextState(states, s[:c] + "U" + s[c+3:])
        
    # Rule 4: UU can be removed
    for c in range(0, len(s) - 1):
        if "UU" == s[c:c+2]:
            addNextState(states, s[:c] + "" + s[c+2:])

    return states

# Given a path, [start, ..., end], return all 
# possible paths reachable in a single step
def extendPath(p):
    states= []
    
    if len(p) == 0:
        return states
    
    nStates = nextStates(p[len(p) - 1])
   
    for nState in nStates:
        cpy = p[:]
        cpy.append(nState)
        states.append(cpy)
        
    return states
        
         
    
    