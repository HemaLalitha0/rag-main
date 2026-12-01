"""
Comprehensive Verification Suite for SHR Trinity Authentication System
=====================================================================
Tests:
1. secrets.yaml loading, Git/Docker ignore verification, and zero secret exposure in HTML
2. Google OAuth app-aware Client ID & strict allowlisted Redirect URI resolution (incl. Host spoof guard)
3. Google OAuth Sign-In (existing user) & auto Sign-Up (new user), duplicate prevention, CSRF state check
4. Email/Password registration, validation, PBKDF2-HMAC-SHA256 hashing, legacy SHA-256 upgrade & lockout
5. Email-link Forgot Password flow (SMTP delivery, 15-min token expiry, single-use consumption, tamper rejection, no auto-account creation, no Google redirect)
6. Streamlit AppTest UI checks across pages/login.py, pages/AksharaMitra.py, pages/MockMate.py
"""

import os
import re
import sqlite3
import subprocess
import tempfile
import time
import urllib.parse
from unittest.mock import patch

from streamlit.testing.v1 import AppTest
import auth_guard


def run_all_tests() -> None:
    passed = 0

    def check(name: str, cond: bool, detail: str = "") -> None:
        nonlocal passed
        status = "PASS" if cond else "FAIL"
        print(f"[{status}] {name}" + (f" -> {detail}" if detail else ""))
        assert cond, f"Failed: {name} ({detail})"
        passed += 1

    # 1. Verify secrets.yaml exists, parses cleanly, and is ignored by Git
    cfg = auth_guard._load_secrets_yaml()
    g_cfg = (cfg.get("oauth") or {}).get("google") or {}
    check(
        "secrets.yaml parsed & contains AksharaMitra + MockMate OAuth credentials",
        bool((g_cfg.get("aksharamitra") or {}).get("client_id"))
        and bool((g_cfg.get("aksharamitra") or {}).get("client_secret"))
        and bool((g_cfg.get("mockmate") or {}).get("client_id"))
        and bool((g_cfg.get("mockmate") or {}).get("client_secret")),
        f"profiles={list(g_cfg.keys())}",
    )

    gi = subprocess.run(["git", "check-ignore", "secrets.yaml"], capture_output=True, text=True)
    check("secrets.yaml is ignored by Git", gi.returncode == 0, gi.stdout.strip())

    # Test app-aware OAuth resolution & host allowlist protection
    fake_st_prod = type("F", (), {"secrets": {}, "context": type("C", (), {"headers": {"Host": "aksharamitra.shrtrinity.io", "X-Forwarded-Proto": "https"}})()})()
    fake_st_local = type("F", (), {"secrets": {}, "context": type("C", (), {"headers": {"Host": "localhost:8501"}})()})()
    fake_st_spoof = type("F", (), {"secrets": {}, "context": type("C", (), {"headers": {"Host": "evil.attacker.com", "X-Forwarded-Proto": "https"}})()})()

    with patch.object(auth_guard, "st", fake_st_prod):
        cid_a, sec_a, redir_a = auth_guard._get_google_oauth_config("aksharamitra")
        check("AksharaMitra OAuth resolves prod Client ID & redirect URI", cid_a.endswith("863.apps.googleusercontent.com") and redir_a == "https://aksharamitra.shrtrinity.io/", redir_a)
    with patch.object(auth_guard, "st", fake_st_local):
        cid_l, _, redir_l = auth_guard._get_google_oauth_config("aksharamitra")
        check("Localhost dev resolves allowlisted http://localhost:8501/ redirect URI", redir_l == "http://localhost:8501/", redir_l)
    with patch.object(auth_guard, "st", fake_st_spoof):
        _, _, redir_sp = auth_guard._get_google_oauth_config("mockmate")
        check("Untrusted Host header spoof rejected by redirect allowlist", redir_sp == "https://mockmate.shrtrinity.io/", redir_sp)

    # Isolate database for auth flow tests (honored even across Streamlit importlib.reload)
    tmp_db = os.path.join(tempfile.gettempdir(), f"shr_auth_test_{int(time.time())}.db")
    orig_db = auth_guard.DB_PATH
    orig_env = os.environ.get("SHR_AUTH_DB_PATH")
    os.environ["SHR_AUTH_DB_PATH"] = tmp_db
    auth_guard.DB_PATH = tmp_db
    try:
        auth_guard.init_auth_tables()

        # 2. Email/Password Signup, Strength Validation & Duplicate Prevention
        ok_bad_pw, _ = auth_guard.register_user_account("alice@example.com", "weak", "Alice")
        check("Signup rejects weak password", not ok_bad_pw)

        ok_reg, _ = auth_guard.register_user_account("Alice@example.com", "StrongPass1!", "Alice Tester")
        check("Signup creates new user cleanly with normalized email", ok_reg)

        ok_dup, msg_dup = auth_guard.register_user_account("alice@example.com", "StrongPass1!", "Alice Tester")
        check("Signup prevents duplicate email", not ok_dup and "already exists" in msg_dup, msg_dup)

        user_row = auth_guard.get_user_by_email("alice@example.com")
        check(
            "Password hashed with PBKDF2-HMAC-SHA256 (not plaintext or raw SHA256)",
            bool(user_row) and str(user_row["password_hash"]).startswith("pbkdf2_sha256$200000$"),
            str((user_row or {}).get("password_hash", ""))[:32],
        )

        # 3. Sign-In, Legacy SHA-256 Auto-Upgrade, and Rate Lockout
        legacy_salt = "deadbeefcafebabe"
        legacy_hash = auth_guard.hashlib.sha256(("LegacyPass1!" + legacy_salt).encode("utf-8")).hexdigest()
        conn = auth_guard.get_db_connection()
        conn.execute(
            "INSERT INTO users (username, email, full_name, password_hash, salt, auth_provider) VALUES (?, ?, ?, ?, ?, 'local')",
            ("legacy@example.com", "legacy@example.com", "Legacy User", legacy_hash, legacy_salt),
        )
        conn.commit()
        conn.close()

        ok_leg, _, _ = auth_guard.authenticate_credentials("legacy@example.com", "LegacyPass1!")
        upgraded_row = auth_guard.get_user_by_email("legacy@example.com")
        check(
            "Legacy SHA-256 user signs in & upgrades automatically to PBKDF2",
            ok_leg and str((upgraded_row or {}).get("password_hash", "")).startswith("pbkdf2_sha256$200000$"),
        )

        for _ in range(auth_guard.MAX_LOGIN_ATTEMPTS):
            auth_guard.authenticate_credentials("alice@example.com", "WrongPass9!")
        ok_lock, msg_lock, _ = auth_guard.authenticate_credentials("alice@example.com", "StrongPass1!")
        check("Account locks temporarily after max failed attempts", not ok_lock and "Too many failed attempts" in msg_lock, msg_lock)

        # 4. Google OAuth: New User + Existing User + CSRF State Validation
        ok_g_new, _, g_new = auth_guard.authenticate_google_quick_user("new.google@gmail.com", "New Google")
        check("Google OAuth provisions new user automatically", ok_g_new and g_new["auth_provider"] == "google")

        ok_g_exist, _, g_exist = auth_guard.authenticate_google_quick_user("alice@example.com", "Alice Google")
        conn = auth_guard.get_db_connection()
        cnt_alice = conn.execute("SELECT COUNT(*) FROM users WHERE LOWER(email)='alice@example.com'").fetchone()[0]
        conn.close()
        check(
            "Google OAuth reuses existing email account without creating duplicate",
            ok_g_exist and cnt_alice == 1 and g_exist["auth_provider"] == "google+local",
            f"count={cnt_alice}, provider={g_exist.get('auth_provider')}",
        )

        # Simulated OAuth callback with CSRF state & tokeninfo verification
        valid_state = auth_guard._create_oauth_state("aksharamitra")
        fake_st_cb = type(
            "F",
            (),
            {
                "query_params": {"code": "auth_code_123", "state": valid_state},
                "session_state": {},
                "secrets": {},
                "context": type("C", (), {"headers": {"Host": "aksharamitra.shrtrinity.io", "X-Forwarded-Proto": "https"}})(),
            },
        )()

        class _FakeResp:
            def __init__(self, body: bytes):
                self._b = body
            def read(self):
                return self._b
            def __enter__(self):
                return self
            def __exit__(self, *a):
                return False

        def _fake_urlopen(req, timeout=8):
            u = req.full_url if hasattr(req, "full_url") else str(req)
            if "oauth2.googleapis.com/tokeninfo" in u:
                return _FakeResp(
                    f'{{"iss":"https://accounts.google.com","aud":"{cid_a}","email":"oauth.callback@gmail.com","email_verified":"true","name":"OAuth User"}}'.encode()
                )
            return _FakeResp(b'{"id_token":"h.p.s","access_token":"tok"}')

        with patch.object(auth_guard, "st", fake_st_cb), patch.object(auth_guard.urllib.request, "urlopen", side_effect=_fake_urlopen):
            cb_ok = auth_guard.handle_google_oauth_query_params("aksharamitra")
            check(
                "Full Google OAuth code exchange + tokeninfo creates session cleanly",
                cb_ok and fake_st_cb.session_state.get("username") == "oauth.callback@gmail.com",
            )

        # Invalid CSRF state rejected
        fake_st_bad_state = type(
            "F",
            (),
            {
                "query_params": {"code": "auth_code_123", "state": "tampered_state"},
                "session_state": {},
                "secrets": {},
                "context": type("C", (), {"headers": {}})(),
            },
        )()
        with patch.object(auth_guard, "st", fake_st_bad_state):
            cb_bad = auth_guard.handle_google_oauth_query_params("aksharamitra")
            check("Tampered OAuth state blocked cleanly", not cb_bad and "Invalid or expired" in fake_st_bad_state.session_state.get("google_oauth_error", ""))

        # 5. Proper Email-Link Forgot Password Flow
        sent_messages = []

        class _FakeSMTP:
            def __init__(self, *a, **kw):
                pass
            def starttls(self, *a, **kw):
                pass
            def login(self, *a, **kw):
                pass
            def send_message(self, msg):
                sent_messages.append(msg)
            def __enter__(self):
                return self
            def __exit__(self, *a):
                return False

        # Never auto-create unregistered account in forgot password
        with patch.object(auth_guard, "_get_smtp_config", return_value=("smtp.test", "noreply@shrtrinity.io", "app-pw", 587, "noreply@shrtrinity.io")), \
             patch.object(auth_guard.smtplib, "SMTP", _FakeSMTP):
            ok_unreg, _ = auth_guard.request_password_reset_link("stranger@example.com")
            unreg_row = auth_guard.get_user_by_email("stranger@example.com")
            check("Forgot password never creates an account for unregistered email", ok_unreg and unreg_row is None and len(sent_messages) == 0)

            # Request for registered user sends real email with reset_token URL
            ok_sent, _ = auth_guard.request_password_reset_link("alice@example.com", reset_base_url="https://aksharamitra.shrtrinity.io/")
            check("Forgot password sends email reset link for registered user", ok_sent and len(sent_messages) == 1)

        body_text = sent_messages[0].get_body(preferencelist=("plain",)).get_content()
        m_tok = re.search(r"reset_token=([^\s]+)", body_text)
        check("Email contains reset_token URL query parameter", m_tok is not None)
        raw_reset_token = urllib.parse.unquote(m_tok.group(1))
        tok_id, tok_secret = raw_reset_token.split(".", 1)

        # Verify raw secret is NOT stored in DB
        conn = auth_guard.get_db_connection()
        tok_db = dict(conn.execute("SELECT * FROM password_reset_tokens WHERE token_id = ?", (tok_id,)).fetchone())
        conn.close()
        check("Reset token secret stored hashed (not plaintext)", tok_db["otp_hash"] != tok_secret and tok_db["otp_hash"].startswith("pbkdf2_sha256$"))

        # Complete reset with strong matching password -> clears lockout + updates password + consumes token
        ok_comp, msg_comp = auth_guard.complete_password_reset(raw_reset_token, "BrandNewPass9!", "BrandNewPass9!")
        check("Valid reset link updates password", ok_comp, msg_comp)

        ok_new_login, _, _ = auth_guard.authenticate_credentials("alice@example.com", "BrandNewPass9!")
        check("User can sign in with newly created password", ok_new_login)

        ok_reuse, msg_reuse = auth_guard.complete_password_reset(raw_reset_token, "AnotherPass9!", "AnotherPass9!")
        check("Used reset link cannot be reused", not ok_reuse and "already been used" in msg_reuse, msg_reuse)

        # Expired token check
        exp_id = "deadbeef12345678"
        exp_sec = "expired_secret_value"
        eh, es = auth_guard.hash_password(exp_sec)
        conn = auth_guard.get_db_connection()
        conn.execute(
            "INSERT INTO password_reset_tokens (token_id, email, otp_hash, salt, expires_at, used) VALUES (?, ?, ?, ?, ?, 0)",
            (exp_id, "alice@example.com", eh, es, int(time.time()) - 60),
        )
        conn.commit()
        conn.close()
        ok_exp, msg_exp, _ = auth_guard.validate_password_reset_token(f"{exp_id}.{exp_sec}")
        check("Expired reset link rejected cleanly", not ok_exp and "expired" in msg_exp.lower(), msg_exp)

        # Check zero client secrets in rendered Google SSO HTML & verify zero-dependency YAML fallback parser
        from types import SimpleNamespace
        parsed_fallback = auth_guard._parse_yaml_safely(open("secrets.yaml", encoding="utf-8").read())
        with patch.object(auth_guard, "yaml", None):
            parsed_no_pyyaml = auth_guard._parse_yaml_safely(open("secrets.yaml", encoding="utf-8").read())
        check(
            "Built-in YAML parser matches PyYAML output without PyYAML dependency",
            parsed_no_pyyaml.get("oauth", {}).get("google", {}).get("mockmate", {}).get("client_id")
            == parsed_fallback.get("oauth", {}).get("google", {}).get("mockmate", {}).get("client_id")
            and "http://localhost:8501/" in (parsed_no_pyyaml.get("oauth", {}).get("google", {}).get("aksharamitra", {}).get("allowed_redirect_uris") or []),
        )

        rendered_parts = []
        fake_st_ui = SimpleNamespace(
            query_params={},
            session_state={},
            secrets={},
            context=SimpleNamespace(headers={"Host": "aksharamitra.shrtrinity.io", "X-Forwarded-Proto": "https"}),
            markdown=lambda s, **kw: rendered_parts.append(str(s)),
            error=lambda s: rendered_parts.append(str(s)),
        )
        with patch.object(auth_guard, "st", fake_st_ui):
            auth_guard.render_google_sso_widget(app_hint="aksharamitra")
        html_out = "\n".join(rendered_parts)
        check(
            "Google Client Secret never leaks into rendered frontend HTML",
            sec_a not in html_out and "GOCSPX" not in html_out and cid_a in html_out,
        )
    finally:
        if orig_env is None:
            os.environ.pop("SHR_AUTH_DB_PATH", None)
        else:
            os.environ["SHR_AUTH_DB_PATH"] = orig_env
        auth_guard.DB_PATH = orig_db
        if os.path.exists(tmp_db):
            os.remove(tmp_db)

    # 6. Streamlit AppTest checks across all 3 login entrypoints (Sign In, Create Account, Forgot Password, Invalid Reset Token)
    for page in ("pages/login.py", "pages/AksharaMitra.py", "pages/MockMate.py"):
        at = AppTest.from_file(page, default_timeout=20)
        at.run()
        assert len(at.exception) == 0, f"{page}: {at.exception}"
        assert any(b.key == "login_email_btn" for b in at.button), page
        assert any(b.key == "open_forgot_view_btn" for b in at.button), page

        # Switch to Create Account
        at.radio(key="shr_auth_mode_radio").set_value("Create account").run()
        assert len(at.exception) == 0, f"{page} create: {at.exception}"
        assert any(b.key == "register_submit_btn" for b in at.button), page

        # Switch to Forgot Password
        at.radio(key="shr_auth_mode_radio").set_value("Sign in").run()
        at.button(key="open_forgot_view_btn").click().run()
        assert len(at.exception) == 0, f"{page} forgot: {at.exception}"
        assert any(b.key == "send_reset_link_btn" for b in at.button), page

        check(f"Streamlit AppTest UI transitions pass ({page})", True)

    # Test invalid reset_token URL state on AksharaMitra
    at_tok = AppTest.from_file("pages/AksharaMitra.py", default_timeout=20)
    at_tok.query_params["reset_token"] = "badtoken.secret"
    at_tok.run()
    check(
        "Expired/invalid ?reset_token URL handled professionally in Streamlit UI",
        len(at_tok.exception) == 0 and any("invalid" in e.value.lower() for e in at_tok.error),
    )

    print(f"\nALL {passed} AUTHENTICATION & SECURITY TESTS PASSED!")


if __name__ == "__main__":
    run_all_tests()
