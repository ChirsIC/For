import time
'''
for col in range(3):
    print("-", end=" ")
print()
for col in range(3):
    print("-", end=" ")
print()
for col in range(3):
    print("-", end=" ")
'''
start_time = time.time()

for row in range(3):
    for col in range(3):
        print("-", end=" ")
    print()

end_time = time.time()

exeption_time = end_time - start_time
print(f"Time Elapsed: {exeption_time} seconds")