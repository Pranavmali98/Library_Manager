from library_system.member import Member

def test_member_limit():
    m = Member("Test", "M1")
    for i in range(5):
        m.borrow_book(str(i))
    assert not m.can_borrow()