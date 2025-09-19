for i in range(12):
    print(f"10 X {i+1} = {10 * (i+1)}")
    if i==10:
        break

print("now using while loop")
j = 1
while j<=6:
    print("iteration is ",j)
    print(f"10 X {j} = {10 * (j + 1)}")
    j += 1
    continue

for i in range(20):
    if (i==7):
        print("skip")
        continue
    print(f"5 X {i + 1} = {5 * (i + 1)}")
# break means end loop and leave
# continue means leave the iteration and leave

for i in range(20):
    if i != 7:
        print(f"5 X {i + 1} = {5 * (i + 1)}")
        continue
    print("skip")