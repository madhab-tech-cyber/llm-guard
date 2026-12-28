from pipeline.dashboard import render_dashboard, demo_runs
def test_dashboard_real_data():
    html = render_dashboard(demo_runs())
    assert "ALLOW" in html and "BLOCK" in html and "ignore previous" in html
    assert "linear-gradient" not in html and "backdrop-filter" not in html
def test_dashboard_empty_state():
    html = render_dashboard([])
    assert "No runs yet" in html
