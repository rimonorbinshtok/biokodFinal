import math
points = []
f = open("3W8W.pdb", "r")

for line in f:
    if line.startswith("ATOM"):
        chain = line[21]
        if chain == "A":
            x = float(line[30:38])
            y = float(line[38:46])
            z = float(line[46:54])
            points.append((x, y, z))
f.close()

if len(points) < 2:
    print("Not enough atoms")
    exit()
max_distance = 0
for i in range(len(points)):
    for j in range(i+1, len(points)):
        x1, y1, z1 = points[i]
        x2, y2, z2 = points[j]
        
        dx = x1 - x2
        dy = y1 - y2
        dz = z1 - z2
        
        distance = math.sqrt(dx*dx + dy*dy + dz*dz)
        
        if distance > max_distance:
            max_distance = distance

print("Number of atoms in chain A:", len(points))
print("Maximum distance in chain A:", max_distance)