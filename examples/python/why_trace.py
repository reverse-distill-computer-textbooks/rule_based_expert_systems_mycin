"""Explain routing by ordered rules with explicit missing input evidence."""
import sys

# Bit 0 = repair tag; bit 1 = catalogued; bit 2 = returns barcode.
RULES = [("repair",1), ("shelve",6)]
def route(facts):
    trace = []
    for label, requires in RULES:
        missing = requires & ~facts
        trace.append((label, missing))
        if not missing:
            return label, trace
    return "review", trace

def test():
    routes=["review","repair","review","repair","review","repair","shelve","repair"]
    for facts, expected in enumerate(routes):
        answer, trace = route(facts)
        assert answer == expected
        assert trace[0] == ("repair",0 if facts % 2 else 1)
        assert len(trace) == (1 if facts % 2 else 2)
        if len(trace)==2:
            assert trace[1] == ("shelve",6-(facts & 6))
    print("8 routing traces checked")

if __name__ == "__main__":
    if "--test" in sys.argv:
        test()
    else:
        answer, trace=route(6)
        for label, missing in trace:
            print(f"{label}: missing {missing}")
        print(f"route: {answer}")
