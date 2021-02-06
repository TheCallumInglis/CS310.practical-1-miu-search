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

# Part 3
# breadthFirstSearch("MIUUIIIIII")
# dfs_iter("MIUIIIIUIUIIIIU") vs bfs("MIUIIIIUIUIIIIU") | dfs_iter wins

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

def breadthFirstSearch(goalString):
    extendPathCalled = 0
    maxAgenda = 0
    LIMIT = 100000
    
    agenda = [["MI"]]
    
    while len(agenda) > 0:
        currentPath = agenda.pop(0)
        
        if (extendPathCalled > LIMIT):
            return []

        if (goalString == currentPath[len(currentPath) - 1]):
            print ("Path Length  \t\t%i \n"
                   "Current Path \t\t%s \n"
                   "Extend Path Called\t%i \n"
                   "Max Agenda Length\t%i" %
                   (len(currentPath), currentPath, extendPathCalled, maxAgenda))
            return currentPath
        
        agenda += extendPath(currentPath)
        extendPathCalled += 1
        maxAgenda = max(len(agenda), maxAgenda)
    
def depthlimited_dfs(goalString, limit):
    extendPathCalled = 0
    maxAgenda = 0
    
    agenda = [["MI"]]
    
    while len(agenda) > 0:
        currentPath = agenda.pop(0)
        
        if (goalString == currentPath[len(currentPath) - 1]):
            return {"Path Length" : len(currentPath),
                    "extendPathCalled" : extendPathCalled,
                    "maxAgenda" : maxAgenda,
                    "currentPath" : currentPath}
        
        if (len(currentPath) < limit):
            agenda = extendPath(currentPath) + agenda
            extendPathCalled += 1
            maxAgenda = max(len(agenda), maxAgenda)
            
    return {"Path Length" : 0,
            "extendPathCalled" : extendPathCalled,
            "maxAgenda" : maxAgenda,
            "currentPath" : []}

def dfs_iter(goalString):
    limit = 2
    extendPathCalled = 0

    result = {"currentPath" : []}
    
    while (result["currentPath"] == []):
        result = depthlimited_dfs(goalString, limit)
        limit += 1
        extendPathCalled += result["extendPathCalled"]
        
    print ("Path Length  \t\t%i \n"
            "Current Path \t\t%s \n"
            "Extend Path Called\t%i \n"
            "Max Agenda Length\t%i" %
            (len(result["currentPath"]), result["currentPath"], extendPathCalled, result["maxAgenda"]))
    
