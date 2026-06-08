# conftest.py
import pytest
import requests


@pytest.fixture(scope="function")
def session():
    sess = requests.Session()
    yield sess
    sess.close()
