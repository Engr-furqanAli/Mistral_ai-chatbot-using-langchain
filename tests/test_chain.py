from unittest.mock import MagicMock, patch


def test_build_chain_returns_chain():
    with patch("app.chain.get_llm", return_value=MagicMock()):
        from app.chain import build_chain
        chain = build_chain()
        assert chain is not None


def test_respond_rejects_empty_input():
    from app.ui import _respond
    results = list(_respond("", "user", None))
    assert "⚠️" in results[0]


def test_respond_rejects_whitespace():
    from app.ui import _respond
    results = list(_respond("   ", "user", None))
    assert "⚠️" in results[0]
