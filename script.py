# -*- coding: utf-8 -*-

import time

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
    LIMIT = 1000
    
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
    
def bfs_with_dict(goalString):
    extendPathCalled = 0
    maxAgenda = 0
    LIMIT = 100000
    
    agenda = ["MI"]
    
    parents = {
        "MI" : False
    }
    currentPath = []
    
    if goalString == 'MI':
        return ["MI"]
    
    if len(goalString) < 3 or not type(goalString) == str:
        return []
    
    while (len(agenda) > 0):
        current = agenda.pop(0)
        
        if (extendPathCalled > LIMIT):
            return []
        
        if current == goalString:
            currentPath.append(current)
            parent = parents[current]
            
            while parents[parent]:
                currentPath.append(parent)
                parent = parents[parent]
                
            currentPath.append("MI")
            currentPath.reverse()
            
            print ("Path Length  \t\t%i \n"
                "Current Path \t\t%s \n"
                "Extend Path Called\t%i \n"
                "Max Agenda Length\t%i" %
                (len(currentPath), currentPath, extendPathCalled, maxAgenda))
            return currentPath
        
        nextStatesList = nextStates(current)
        extendPathCalled += 1
        
        # However, we notice that the first time breadth-first search encounters 
        # a new node, it will be at the smallest possible depth
        for nextState in nextStatesList:
            if nextState not in parents:
                parents[nextState] = current
                agenda.append(nextState)
        
        maxAgenda = max(len(agenda), maxAgenda)
                
    return[]
    
def estimateSteps(current, goal):
    return estimateSteps2(current, goal)
    return int(current != goal)

def estimateSteps2(current, goal):
    steps = 0
    
    if (current == goal):
        return steps
    
    current_numIs = current.count("I")
    current_numUs = current.count("U")
    
    current_sumIs = current_numIs + (3 * current_numUs) # U's count for 3 I's
    #print ("current_sumIs: %i" % current_sumIs)
    
    goal_numIs = goal.count("I")
    goal_numUs = goal.count("U")
    
    goal_sumIs = goal_numIs + (3 * goal_numUs) # U's count for 3 I's
    #print ("goal_sumIs: %i" % goal_sumIs)
    
    diffIs = current_numIs - goal_numIs
    diffUs = current_numUs - goal_numUs
    diffSum = current_sumIs - goal_sumIs
    diffLen = len(current) - len(goal)
    
    # How many of the current chars match from the start
    matchiness = 0
    for i in range(0, min(len(current), len(goal))):
        if (current[i] == goal[i]):
            matchiness += 1
        else:
            break
    
    diffAdd = (abs(diffIs + diffUs) + abs(diffSum) + abs(diffLen)) / 10 + matchiness / 100
    
    if (goal_sumIs % 3 == 0):
        return float('inf') # We can not make this string
    
    if (goal_sumIs % 3 == 1):

        # Double until we are longer than goal_sumIs
        cpy_current_sumIs = current_sumIs

        while cpy_current_sumIs < goal_sumIs:
            steps += 1
            cpy_current_sumIs = cpy_current_sumIs * 2
            
        while not cpy_current_sumIs % 3 == 1:
            cpy_current_sumIs = cpy_current_sumIs * 2
            steps += 1
        
        diff = cpy_current_sumIs - goal_sumIs
        
        while not diff % 6 == 0:
            steps += 1
            cpy_current_sumIs += 3
            diff = cpy_current_sumIs - goal_sumIs
            
        steps += diff / 6        
        return steps + diffAdd
    
    elif (goal_sumIs % 3 == 2):
        # Double until we are longer than goal_sumIs
        cpy_current_sumIs = current_sumIs
        
        while cpy_current_sumIs < goal_sumIs:
            steps += 1
            cpy_current_sumIs = cpy_current_sumIs * 2
            
        while not cpy_current_sumIs % 3 == 2:
            cpy_current_sumIs = cpy_current_sumIs * 2
            steps += 1
            
        diff = cpy_current_sumIs - goal_sumIs
        
        while not diff % 6 == 0:
            steps += 1
            cpy_current_sumIs += 3
            diff = cpy_current_sumIs - goal_sumIs
            
        steps += diff / 6
        
        return steps + diffAdd

    else:
        return float('inf')

# With help from https://stackoverflow.com/a/2258273
def getMinFromAgenda(agenda):
    return sorted(agenda.items(), key=lambda x: x[1])[0][0]

def aStar(goalString):
    extendPathCalled = 0
    maxAgenda = 0
    LIMIT = 50000
    
    initialEstimate = estimateSteps("MI", goalString)
    if (initialEstimate == float('inf')):
        return []
    
    agenda = {
        "MI" : initialEstimate
    }
    
    visited = {}
    
    parents = {
        "MI" : False
    }
    
    while (len(agenda) > 0): 
        if (len(visited) > LIMIT):
            return []
        
        nextToSearch = getMinFromAgenda(agenda)
        
        if (goalString == nextToSearch):
            currentPath = [nextToSearch]
            parent = nextToSearch
            
            while (parents.get(parent)): # Reconstruct Path
                parent = parents.get(parent)
                currentPath.append(parent) # Will reverse later on
            
            currentPath.reverse()
            
            print ("Path Length  \t\t%i \n"
                "Current Path \t\t%s \n"
                "Extend Path Called\t%i \n"
                "Max Agenda Length\t%i" %
                (len(currentPath), currentPath, extendPathCalled, maxAgenda))
            return currentPath
    
        nStates = nextStates(nextToSearch)
        extendPathCalled += 1
        
        for nState in nStates:
            if nState not in visited:
                agenda[nState] = estimateSteps(nState, goalString)
                parents[nState] = nextToSearch;
            
        # Remove from agenda and add to visited list
        visited[nextToSearch] = agenda[nextToSearch]
        del agenda[nextToSearch]
        maxAgenda = max(len(agenda), maxAgenda)
        
        #print (agenda)
        
        #time.sleep(0.1)
        
    return []