"""Histogram equaliser simulator."""
from collections import Counter
def histogram(pixels,levels=16):
    c=Counter(pixels); return [c.get(i,0) for i in range(levels)]
def equalize(pixels,levels=16):
    hist=histogram(pixels,levels); cdf=[]; total=0
    for h in hist: total+=h; cdf.append(total)
    cdf_min=next(v for v in cdf if v); n=len(pixels)
    mapping=[round((cdf[i]-cdf_min)/max(1,n-cdf_min)*(levels-1)) for i in range(levels)]
    return [mapping[p] for p in pixels],mapping
def demo():
    pixels=[2,3,3,4,4,4,5,5,6,6,6,7,8,8,9,10]*4
    eq,mapping=equalize(pixels)
    print("Before hist:",histogram(pixels)); print("Mapping:",mapping)
    print("After hist :",histogram(eq))
    print("Range before",min(pixels),max(pixels),"after",min(eq),max(eq))
if __name__=="__main__": demo()
