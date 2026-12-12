# math.hd-ym.2024.q21.1: Q = 3,1,2,2,3,1,2,3 ; but m^2 terms needed -> check the stem's sequence length
Q=[3,1,2,2,3,1,2,3]
print('len',len(Q),'(m^2 must equal len; m=max=3 -> 9)')
def bs(Q,m):
    b=[0]
    for t in range(m):
        b.append(min(n for n in range(b[-1]+1,len(Q)+1) if Q[n-1]>t))
    return b
print(bs(Q,3))
