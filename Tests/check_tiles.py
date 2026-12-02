"""Regression test for the coordinate math in Enhancer.swift."""
import math

for w0,h0 in [(1,1),(100,100),(511,513),(512,512),(1056,1408),(4032,3024),(3024,4032),(8192,256)]:
    factor=max(1,512/min(w0,h0))
    w,h=math.ceil(w0*factor),math.ceil(h0*factor)
    covered=0
    for y in range(0,h,384):
        for x in range(0,w,384):
            tw,th=min(384,w-x),min(384,h-y)
            sx,sy=max(0,min(x-64,w-512)),max(0,min(y-64,h-512))
            assert 0<=x-sx and x-sx+tw<=512
            assert 0<=y-sy and y-sy+th<=512
            covered+=tw*th
    assert covered==w*h
    print(f"PASS: {w0}x{h0}")
