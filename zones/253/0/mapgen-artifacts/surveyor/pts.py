import random
random.seed(3)
print(' '.join(f"{random.uniform(100,400):.2f} {random.uniform(145,380):.2f}" for _ in range(1500)))
