from stack import Stack
openL = ["{","[","("]
closeL = ["}","]",")"]
def check(inp):
    name1 = Stack(10)
    for i in inp:
        if i in openL:
            name1.push(i)
        elif i in closeL:
            pos = closeL.index(i)
            if (name1.size() and(openL[pos] == name1.top())):
                name1.pop()
            else:
                return "unbalanced"
    if name1.size() == 0:
        return "balanced"
    else:
        return "unbalaned"
var = "[(a+b*c)*2]"
print(var,check(var))