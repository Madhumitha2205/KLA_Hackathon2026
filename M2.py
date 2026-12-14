import json
import math

def solve(data):
    a=data["side"]
    stage_error=data["stage_error"]
    care_areas=data["care_areas"]
    H=1.5*a
    V=math.sqrt(3)*a
    half_height=V/2
    shots=set()
    for x,y,w,h in care_areas:
        start_col=math.floor((x-a)/H)
        end_col=math.ceil((x+w+a)/H)
        for col in range(start_col,end_col + 1):
            cx=col*H+stage_error
            offset=(col % 2)*half_height
            start_row=math.floor((y-half_height-offset)/V)
            end_row=math.ceil((y+h+half_height-offset)/V)
            for row in range(start_row,end_row+1):
                cy=row*V+offset+stage_error
                # intersects the rectangular care area
                if (cx+a >= x and cx-a<= x+w and cy+half_height >= y and cy-half_height <= y+h):
                    shots.add((cx, cy))
    return [[round(cx, 6), round(cy, 6)]for cx, cy in sorted(shots)]

with open("Milestone2_input.json","r") as file:
    cases=json.load(file)
output=[]
for case in cases:
    centers=solve(case)
    output.append(centers)
with open("M2_output.json", "w") as file:
    json.dump(output, file, indent=4)
print("Shot centres saved to M2_output.json")