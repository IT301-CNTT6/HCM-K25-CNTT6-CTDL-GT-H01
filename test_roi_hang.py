"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục fitzone: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_hoi_vien_cuoi_hang():
    q = LinkedQueue()
    for m in ["A", "B", "C"]:
        q.enqueue(m)
    assert q.roi_hang("C") is True
    assert q.to_list() == ["A", "B"]
    assert q.size() == 2
    q.enqueue("D")
    assert q.to_list() == ["A", "B", "D"]


def test_roi_hoi_vien_dau_hang():
    q = LinkedQueue()
    for m in ["A", "B", "C"]:
        q.enqueue(m)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C"]
    assert q.peek() == "B"
    assert q.size() == 2

