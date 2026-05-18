"""Тесты Python-прототипа."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'python'))

def test_import():
    import run
    print("[PASS] run.py импортирован")

def test_xml():
    from run import load_xml
    path = os.path.join(os.path.dirname(__file__), '..', 'benchmarks', 'systems', 'cyclic4.xml')
    data = load_xml(path)
    assert data['name'] == 'Cyclic-4'
    print("[PASS] XML парсинг")

if __name__ == '__main__':
    test_import()
    test_xml()
    print("=== Все тесты пройдены ===")
