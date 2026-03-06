from app.ui import get_dashboard_html


def test_dashboard_html_has_core_elements() -> None:
    html = get_dashboard_html()

    assert "Indian Stock Assistant" in html
    assert "id=\"symbol\"" in html
    assert "id=\"analyzeBtn\"" in html
    assert "/analyze/" in html
