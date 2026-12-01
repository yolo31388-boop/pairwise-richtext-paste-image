import pytest
import web.pasteimage as mod

CASES = [
    ("pst_local_copy", (1,)),
    ("pst_lazy_decode", (1,)),
    ("pst_placeholder_rollback", (1,)),
    ("pst_url_renew", (1,)),
    ("pst_style_whitelist", (1,)),
    ("pst_table_convert", (1,)),
    ("load_pasteimage", (1,)),
    ("build_pasteimage", (1,)),
    ("render_pasteimage", (1,)),
    ("validate_pasteimage", (1,)),
    ("metrics_pasteimage", (1,)),
    ("audit_pasteimage", (1,)),
    ("fallback_pasteimage", (1,)),
    ("determinism_pasteimage", (1,)),
    ("replay_pasteimage", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
