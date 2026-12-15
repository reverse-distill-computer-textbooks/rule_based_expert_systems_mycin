"""Detect rules that disagree for at least one shared input."""
from itertools import product
import sys

def conflict(on_a, off_a, output_a, on_b, off_b, output_b):
    return output_a != output_b and not (on_a | on_b) & (off_a | off_b)

def test():
    guards = [(x,y) for x,y in product(range(8), repeat=2) if not x & y]
    for (a,b),(c,d) in product(guards, repeat=2):
        for e,f in product((False,True), repeat=2):
            expected = any(e != f and s & a == a and not s & b and s & c == c and not s & d for s in range(8))
            assert conflict(a,b,e,c,d,f) == expected
    print("2916 rule pairs checked")

if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
    else:
        print("overlap:", str(conflict(1,0,True,2,0,False)).lower())
