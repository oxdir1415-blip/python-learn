#      test_file_stats_counts  -- file_stats("a.txt") возвращает
#                                 lines=4, words=4, chars=28
#                                 (сверять по ключам, не целиком)
#
#      test_missing_file       -- file_stats("нет.txt") is None
#
#      test_merge_two_files    -- merge_stats("a.txt", "b.txt") ==
#                                 {"files": 2, "missing": 0,
#                                  "lines": 6, "words": 7, "chars": 41}
#
#      test_merge_empty        -- merge_stats() == все нули
#
#      ВАЖНО: в тестах импорт такой:
#          import textstats
#      а вызовы -- textstats.merge_stats(...)
#
#   4. Запустить из папки проекта:
#        pytest -v
#      Ожидаемо: 4 passed.
#
#   5. Специально сломать один тест (поменять 28 на 27),
#      убедиться, что pytest показал FAILED и объяснил, что не сошлось.
#      Потом вернуть как было.
#
#   6. git add -A && git commit -m "Add tests"

import textstats


def test_file_stats_counts():
    result = textstats.file_stats("a.txt")
    assert result["lines"] == 4
    assert result["words"] == 4
    assert result["chars"] == 28

def test_missing_file():
    assert textstats.file_stats("нет.txt") is None

def test_merge_two_files():
    result = textstats.merge_stats("a.txt", "b.txt")
    assert result == {"files": 2, "missing": 0, "lines": 6, "words": 7, "chars": 41}

def test_merge_empty():
    assert textstats.merge_stats() == {"files": 0, "missing": 0, "lines": 0, "words": 0, "chars": 0}
