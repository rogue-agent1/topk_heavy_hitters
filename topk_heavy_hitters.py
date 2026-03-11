#!/usr/bin/env python3
"""Top-K heavy hitters — Space-Saving algorithm. Zero deps."""
class SpaceSaving:
    def __init__(self,k):self.k=k;self.counts={};self.min_count=0
    def add(self,item):
        if item in self.counts:self.counts[item]+=1
        elif len(self.counts)<self.k:self.counts[item]=1
        else:
            mn=min(self.counts.values());victim=next(k for k,v in self.counts.items() if v==mn)
            del self.counts[victim];self.counts[item]=mn+1
    def top(self,n=None):return sorted(self.counts.items(),key=lambda x:-x[1])[:n or self.k]

class CountMinSketch:
    def __init__(self,w=1000,d=5):
        import hashlib;self.w=w;self.d=d;self.table=[[0]*w for _ in range(d)]
    def _hash(self,item,i):
        import hashlib;return int(hashlib.md5(f"{item}:{i}".encode()).hexdigest(),16)%self.w
    def add(self,item,count=1):
        for i in range(self.d):self.table[i][self._hash(item,i)]+=count
    def estimate(self,item):return min(self.table[i][self._hash(item,i)] for i in range(self.d))

def test():
    ss=SpaceSaving(3)
    for item in "AABBBCCCCDDDDDEEEEEEFFFFFF":ss.add(item)
    top=ss.top(3)
    assert top[0][0] in 'EF'
    cms=CountMinSketch()
    for c in "AAABBBCCCCC":cms.add(c)
    assert cms.estimate('C')>=5
    print(f"Top-3: {top}");print("All tests passed!")
if __name__=="__main__":test()
