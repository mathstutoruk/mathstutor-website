"""Generate register.html, login.html and account.html in the shared site shell.
Run from the repository root: python3 tools/build_account_pages.py
"""
import sys
sys.path.insert(0, "tools")
from build_pages import page

SCRIPT = '<script src="assets/account.js?v=7" defer></script>'

REGISTER = '''<main id="mainContent" class="acct">
  <div class="wrap acct-grid">
    <section class="acct-intro">
      <p class="pkg-kicker">Student membership</p>
      <h1>Everything you need, in one place</h1>
      <p>Registering is free, and your portal keeps everything for your course together. Students in a live class get the full package for their course. Parents can link to their child's account and follow along.</p>
      <h2 class="pkg-title">With a live class you get</h2>
      <ul class="pkg">
        <li><span class="pkg-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13l2 2 4-4"/></svg></span><div><h3>Homework</h3><p>Set by topic for your course, so you practise what you have just learnt.</p></div></li>
        <li><span class="pkg-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 3h10v18H7z"/><path d="M10 7h4M10 11h4M10 15h2"/></svg></span><div><h3>Past papers</h3><p>Past papers for your exam board, ready for timed practice.</p></div></li>
        <li><span class="pkg-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5h7v15H4zM13 5h7v15h-7z"/><path d="M6.5 9h2M15.5 9h2M6.5 12h2M15.5 12h2"/></svg></span><div><h3>Question packs</h3><p>Printable topic workbooks with full worked solutions.</p></div></li>
        <li><span class="pkg-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="13" rx="2"/><path d="M10 9l5 2.5-5 2.5z"/></svg></span><div><h3>Interactive maths</h3><p>Visual lessons you can pause, drag and explore.</p></div></li>
        <li><span class="pkg-ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 9h10a4 4 0 014 4v1a3 3 0 01-5.2 2L14 14h-4l-1.8 2A3 3 0 013 14v-1a4 4 0 014-4z"/><path d="M8 11v3M6.5 12.5h3M16 12h.01M18 13.5h.01"/></svg></span><div><h3>Interactive games</h3><p>Quick maths games that build speed and confidence.</p></div></li>
      </ul>
    </section>
    <div class="auth-card">
      <form id="registerForm" novalidate>
        <fieldset class="role-pick">
          <legend>I am a</legend>
          <label><input type="radio" name="role" value="student" checked><span>Student</span></label>
          <label><input type="radio" name="role" value="parent"><span>Parent</span></label>
        </fieldset>
        <div class="form-row">
          <div class="form-group"><label for="firstName">First name</label><input id="firstName" name="first_name" autocomplete="given-name" required></div>
          <div class="form-group"><label for="lastName">Last name</label><input id="lastName" name="last_name" autocomplete="family-name" required></div>
        </div>
        <div class="form-group"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="form-group" data-for="student"><label for="course">Your course and exam board</label><select id="course" name="course" data-courses></select></div>
        <p class="hint" data-for="parent" hidden>After signing up, you'll link to your child using the code on their account page.</p>
        <div class="form-row">
          <div class="form-group"><label for="password">Password <span>(8+ characters)</span></label><input id="password" name="password" type="password" autocomplete="new-password" minlength="8" required></div>
          <div class="form-group"><label for="password2">Confirm password</label><input id="password2" name="password2" type="password" autocomplete="new-password" minlength="8" required></div>
        </div>
        <label class="check"><input type="checkbox" name="agree" required><span>I agree to the <a href="website-terms-of-use.html">website terms of use</a> and to my details being used to run this account, as set out in the <a href="privacy-notice.html">privacy notice</a>.</span></label>
        <p id="registerMsg" class="msg" role="alert" hidden></p>
        <button type="submit" class="submit-btn">Create account</button>
        <p class="form-note">Already have an account? <a href="login.html">Log in</a></p>
      </form>
      <p id="registerDone" class="msg ok" role="status" hidden></p>
    </div>
  </div>
</main>'''

LOGIN = '''<main id="mainContent" class="acct">
  <div class="wrap acct-narrow">
    <div class="auth-card">
      <h1>Log in</h1>
      <p class="acct-sub">Welcome back. Log in for your homework, past papers, question packs, interactive maths and games.</p>
      <form id="loginForm">
        <div class="form-group"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
        <div class="form-group"><label for="password">Password</label><input id="password" name="password" type="password" autocomplete="current-password" required></div>
        <p id="loginMsg" class="msg" role="alert" hidden></p>
        <button type="submit" class="submit-btn">Log in</button>
        <div class="auth-links"><button type="button" class="linkish" id="forgotBtn">Forgotten password?</button><a href="register.html">Create an account</a></div>
      </form>
      <form id="resetForm" hidden>
        <div class="form-group"><label for="newPassword">New password <span>(8+ characters)</span></label><input id="newPassword" name="new_password" type="password" autocomplete="new-password" minlength="8" required></div>
        <p id="resetMsg" class="msg" role="alert" hidden></p>
        <button type="submit" class="submit-btn">Save new password</button>
      </form>
    </div>
  </div>
</main>'''

ACCOUNT = '''<main id="mainContent" class="acct">
  <div class="wrap">
    <nav class="preview-switch" id="previewSwitch" aria-label="Preview as" hidden>
      <span>Preview as</span><a href="account.html?preview=student" data-role="student">Student</a><a href="account.html?preview=parent" data-role="parent">Parent</a>
    </nav>
    <div class="dash-head">
      <div><p class="role" id="roleLabel">My account</p><h1 id="hello">My account</h1></div>
      <button type="button" class="btn btn-line" id="logoutBtn">Log out</button>
    </div>
    <p id="loading" class="empty">Loading your account…</p>

    <div id="studentView" hidden>
      <div class="dash-grid">
        <section class="dash-card">
          <h2>My course</h2>
          <label for="myCourse" class="sr">Course and exam board</label>
          <select id="myCourse"></select>
          <p id="courseMsg" class="msg" role="status" hidden></p>
        </section>
        <section class="dash-card navy">
          <h2>Link a parent</h2>
          <p>Give this code to your parent so they can follow your progress from their account.</p>
          <p class="code" id="linkCode">------</p>
        </section>
        <section class="dash-card">
          <h2>Lessons</h2>
          <p>One-to-one or small online groups, matched to your exam board.</p>
          <a class="btn btn-gold" href="contact.html">Book lessons</a>
        </section>
      </div>
      <section class="dash-packs">
        <h2>My membership</h2>
        <div class="pkg-tiles">
          <a class="pkg-tile" href="#myPacksTitle"><h3>Question packs</h3><p>Topic workbooks with worked solutions.</p><span class="pill-s ok">Open</span></a>
          <a class="pkg-tile" href="living-maths/"><h3>Interactive maths</h3><p>Visual lessons to explore.</p><span class="pill-s ok">Open</span></a>
          <div class="pkg-tile"><h3>Homework</h3><p>Set by topic for your course.</p><span class="pill-s">Coming soon</span></div>
          <div class="pkg-tile"><h3>Past papers</h3><p>For your exam board.</p><span class="pill-s">Coming soon</span></div>
          <div class="pkg-tile"><h3>Interactive games</h3><p>Build speed and confidence.</p><span class="pill-s">Coming soon</span></div>
        </div>
      </section>
      <section class="dash-packs">
        <h2 id="myPacksTitle">My question packs</h2>
        <div id="myPacks"></div>
      </section>
    </div>

    <div id="parentView" hidden>
      <div class="dash-grid two">
        <section class="dash-card">
          <h2>My students</h2>
          <div id="children"></div>
        </section>
        <section class="dash-card navy">
          <h2>Link a student</h2>
          <p>Enter the 6-character code from your child's account page.</p>
          <form id="linkForm" class="inline-form">
            <label for="code" class="sr">Link code</label>
            <input id="code" name="code" maxlength="6" autocomplete="off" placeholder="e.g. K7Q2XM">
            <button class="btn btn-gold" type="submit">Link</button>
          </form>
          <p id="linkMsg" class="msg" role="status" hidden></p>
        </section>
      </div>
      <section class="dash-packs" id="childPacksWrap" hidden>
        <h2 id="childPacksTitle">Question packs</h2>
        <div id="childPacks"></div>
      </section>
    </div>
  </div>
</main>'''

for name, title, desc, main in [
    ("register.html", "Create an account | mathstutor.co.uk", "Student membership: homework, past papers, question packs, interactive maths and interactive games for your course and exam board.", REGISTER),
    ("login.html", "Log in | mathstutor.co.uk", "Log in to your mathstutor.co.uk student or parent account.", LOGIN),
    ("account.html", "My account | mathstutor.co.uk", "Your mathstutor.co.uk account.", ACCOUNT),
]:
    meta = f'<title>{title}</title>\n<meta name="description" content="{desc}">'
    if name == "account.html":
        meta += '\n<meta name="robots" content="noindex">'
    html = page(meta, "login", main, SCRIPT).replace('<body class="page">', f'<body class="page" data-account="{name[:-5]}">')
    open(name, "w", encoding="utf-8").write(html)
    print("built", name)
