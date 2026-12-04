import pytest
import ai.streamscroll as mod

CASES = [
    ("sts_user_intent", (1,)),
    ("sts_paced_append", (1,)),
    ("sts_bottom_reserve", (1,)),
    ("sts_session_bind", (1,)),
    ("sts_connection_release", (1,)),
    ("sts_frame_merge", (1,)),
    ("load_streamscroll", (1,)),
    ("build_streamscroll", (1,)),
    ("render_streamscroll", (1,)),
    ("validate_streamscroll", (1,)),
    ("metrics_streamscroll", (1,)),
    ("audit_streamscroll", (1,)),
    ("fallback_streamscroll", (1,)),
    ("determinism_streamscroll", (1,)),
    ("replay_streamscroll", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
