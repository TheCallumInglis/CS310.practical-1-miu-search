# -*- coding: utf-8 -*-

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
    if "UU" in s:
        addNextState(states, s.replace("UU", ""))

    return states