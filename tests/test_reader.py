import pytest

from magnify.reader import Reader


def test_missing_pattern_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        list(Reader()(str(tmp_path / "nothing*.zarr")))


def test_non_zarr_match_raises_helpful_error(tmp_path):
    (tmp_path / "notzarr").mkdir()
    pattern = str(tmp_path / "not*")
    with pytest.raises(ValueError, match="as a zarr group") as excinfo:
        list(Reader()(pattern))
    message = str(excinfo.value)
    assert str(tmp_path / "notzarr") in message
    assert repr(pattern) in message
    assert excinfo.value.__cause__ is not None
    assert str(excinfo.value.__cause__) in message
