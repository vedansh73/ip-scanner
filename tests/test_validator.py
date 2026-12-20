import pytest
from src.validator import expand_targets

def test_private_blocked():
    with pytest.raises(ValueError):
        expand_targets("192.168.1.1")

def test_cidr_allowed():
    assert [str(x) for x in expand_targets("192.168.1.0/30", True)] == ["192.168.1.1", "192.168.1.2"]
