import sys; sys.path.insert(0,'.')
from app import score,chain
def test_score(): assert score([{"minutes":10,"done":True}])["rate"]==1.0
def test_empty(): assert score([])["total_minutes"]==0
def test_chain_changes(): assert chain([{"a":1}])!=chain([{"a":2}])
