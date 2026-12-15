import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong


def test_queue_rong_va_cap_nhat_tail():
    q = LinkedQueue()
    with pytest.raises(IndexError, match="hàng đợi rỗng"):
        q.dequeue()
    q.enqueue("A")
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_xoa_dau_giua_cuoi():
    q = LinkedQueue()
    for x in ["A", "B", "C"]:
        q.enqueue(x)
    assert q.roi_hang("A")
    assert q.roi_hang("C")
    assert q.to_list() == ["B"]
    assert q.roi_hang("B")
    assert q.is_empty()


def test_stack_empty_clear():
    s = LinkedStack()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.pop()
    with pytest.raises(IndexError, match="ngăn xếp rỗng"):
        s.peek()
    s.push(1)
    s.push(2)
    s.clear()
    assert s.size() == 0 and s.is_empty()


def test_lich_duplicate_undo_redo_and_new_action():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    with pytest.raises(ValueError, match="Xe đã có lịch sạc"):
        lich.dat_lich("51K-111.11")
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.lam_lai() == "51K-111.11"
    lich.hoan_tac()
    lich.dat_lich("30A-222.22")
    assert lich.lam_lai() is None


def test_tram_validate_priority_duplicate_and_remove():
    tram = TramSac()
    assert tram.xe_den("51k-111.11", "19") == ("uu_tien", "51K-111.11")
    assert tram.xe_den("30A-222.22", "20") == ("thuong", "30A-222.22")
    with pytest.raises(ValueError, match="Xe đã có trong hàng chờ"):
        tram.xe_den("51K-111.11", "10")
    assert tram.roi_hang("51K-111.11")
    with pytest.raises(ValueError, match="Biển số không hợp lệ"):
        tram.roi_hang("abc")


def test_tram_fairness_and_recent_limit():
    tram = TramSac()
    for i in range(1, 5):
        tram.xe_den(f"51K-{i:03d}.11", "10")
    tram.xe_den("30A-999.99", "80")
    assert [tram.goi_xe() for _ in range(4)] == [
        "51K-001.11", "51K-002.11", "51K-003.11", "30A-999.99"
    ]
    assert len(tram.gan_day) == 4


def test_tien_sac_edges():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(30) == 115000
    assert tien_sac(35) == 137500
    with pytest.raises(ValueError):
        tien_sac(-1)


def test_bo_phien_xong_khong_sua_dau_vao():
    ds = [{"trang_thai": "xong"}, {"trang_thai": "dang_sac"},
          {"trang_thai": "xong"}, {"trang_thai": "cho"}]
    ket_qua = bo_phien_xong(ds)
    assert ket_qua == [ds[1], ds[3]]
    assert len(ds) == 4
    assert ket_qua is not ds
