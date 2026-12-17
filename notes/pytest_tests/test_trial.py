from notes.models import Note


def test_database_is_empty(db):
    assert Note.objects.count() == 0
