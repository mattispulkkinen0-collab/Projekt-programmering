#placerar en person på en bana efter idrottsgren

def stations_for(gren):
        
    if gren == "LJ" or gren == "TJ":
        return ["LJ1","LJ2"]
    
    if gren =="100M":
        return["Track 1"]
    if gren == "200M":
        return ["Track 1"]
    if gren=="400M":
        return["Track 1"]
    if gren== "800M":
        return ["Track 2"]
    if gren == "1600M":
        return ["Track 2"]

