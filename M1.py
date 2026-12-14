import json
import math

def solve(data):
    a=data["side"]
    care_areas=data["care_areas"]
    H=1.5*a #horizontal spacing
    V = math.sqrt(3)*a #vertical spacing
    half_height=V/2
    shots=set() #to remove duplicates
    for x, y, w, h in care_areas:
        # Find the columns that intersect the rectangle
        start_col=math.floor((x-a)/H)
        end_col=math.ceil((x+w+a)/H)
        for col in range(start_col,end_col + 1):
            cx=col*H
            offset=(col % 2)*half_height
            start_row=math.floor((y-half_height-offset)/V)
            end_row=math.ceil((y+h+half_height-offset)/V)
            for row in range(start_row,end_row+1):
                cy=row*V+offset
                # intersects the rectangular care area
                if (cx+a >= x and cx-a<= x+w and cy+half_height >= y and cy-half_height <= y+h):
                    shots.add((cx, cy))
    #return [[f"{int(round(cx)):.6f}", f"{int(round(cy)):.6f}"] for cx, cy in sorted(shots)]
    #return [[f"{cx:.6f}",f"{cy:.6f}"] for cx,cy in sorted(shots)]
    return [[round(cx, 6), round(cy, 6)]for cx, cy in sorted(shots)]
    
# Read input JSON
with open("Milestone1_input.json","r") as file:
    cases=json.load(file)
output = []
for case in cases:
    centres=solve(case)
    output.append(centres)
# Save output JSON
with open("M1_output.json", "w") as file:
    json.dump(output, file, indent=4)
print("Shot centres saved to M1_output.json")
