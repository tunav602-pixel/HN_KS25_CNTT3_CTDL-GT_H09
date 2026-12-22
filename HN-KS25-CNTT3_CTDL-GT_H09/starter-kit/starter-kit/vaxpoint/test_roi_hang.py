from hang_doi import LinkedQueue


def test_roi_khach_tiem_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("VX-1")
    q.enqueue("VX-2")
    q.enqueue("VX-3")

    assert q.roi_hang("VX-3") is True
    q.enqueue("VX-4")

    assert q.to_list() == ["VX-1", "VX-2", "VX-4"]
    assert q.size() == 3


def test_roi_khach_tiem_dau_hang():
    q = LinkedQueue()
    q.enqueue("VX-1")
    q.enqueue("VX-2")

    assert q.roi_hang("VX-1") is True
    assert q.dequeue() == "VX-2"
    assert q.is_empty() is True