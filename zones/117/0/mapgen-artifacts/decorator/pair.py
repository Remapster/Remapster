exec(open('mapgen-artifacts/feet.py').read())
for j in('rock-mid-2','rock-mid-6','rock-mid-1'):print('GAP',j,S['rock-mid-3'].distance(S[j]))
for j in('rock-southwest-2','rock-southwest-3','rock-southwest-4'):print('GAP sw1',j,S['rock-southwest-1'].distance(S[j]))
