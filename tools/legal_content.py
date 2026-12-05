"""Wording for the legal and policy pages. Edit here, then run tools/build_legal.py."""

UPDATED = "28 November 2026"

CH = ('<a href="https://find-and-update.company-information.service.gov.uk/company/17469182">'
      'Companies House</a>')
CONTACT = '<a href="contact.html">contact form</a>'

PAGES = []

# ---------------------------------------------------------------- privacy
PAGES.append(dict(
    slug="privacy-notice", short="Privacy notice", title="Privacy notice",
    desc="How Maths Tutor Limited collects, uses and protects personal information about students, parents and website visitors.",
    intro="How we collect, use and look after personal information about students, parents, carers and visitors to this website.",
    body=f"""
<h2>Who we are</h2>
<p>This website and the tuition it describes are run by Maths Tutor Limited, a company registered in England and Wales (company number 17469182). Our registered office address is shown on {CH}. Maths Tutor Limited is the data controller for the personal information described here.</p>
<p>If you have a question about this notice or your information, please use our {CONTACT} and mark it “Privacy”.</p>
<p>Students can read a shorter version written for them in our <a href="childrens-privacy-notice.html">children's privacy notice</a>.</p>

<h2>What we collect</h2>
<ul>
<li><strong>Enquiries:</strong> your name, email address, phone number if you give it, and what you tell us about the student, such as year group, exam board and the help they need.</li>
<li><strong>Accounts:</strong> if you register, your name, email address, account type (student or parent), chosen course and which student accounts a parent has linked. Passwords are handled by our account provider and are never visible to us.</li>
<li><strong>Lessons:</strong> lesson dates, attendance, work set and progress notes, and any information you choose to share that helps us teach, such as access arrangements.</li>
<li><strong>Payments:</strong> what has been paid and when. We do not store card details.</li>
<li><strong>Safeguarding:</strong> records of any safeguarding concern, kept securely and separately, as set out in our <a href="safeguarding-and-student-code-of-conduct.html">safeguarding policy</a>.</li>
<li><strong>Technical information:</strong> when you visit the site, your browser sends information such as your IP address to the services that deliver the site. We do not use analytics or advertising cookies. See our <a href="cookie-policy.html">cookie policy</a>.</li>
</ul>

<h2>How we use it, and our lawful basis</h2>
<ul>
<li><strong>To answer enquiries and arrange lessons</strong>: to take steps you have asked for before entering a contract, and then to perform that contract.</li>
<li><strong>To teach, set work and run student and parent accounts</strong>: to perform our contract with you.</li>
<li><strong>To keep financial records</strong>: to meet our legal obligations, including tax law.</li>
<li><strong>To keep children safe</strong>: our legitimate interests and, where it applies, the vital interests of the child or substantial public interest (safeguarding of children) under the Data Protection Act 2018.</li>
<li><strong>To improve our teaching and website and to protect against misuse</strong>: our legitimate interests.</li>
</ul>
<p>Information about health or special educational needs is only collected when you choose to share it so that we can teach appropriately, and is used for nothing else. We will only send you news or marketing emails if you have asked to receive them, and you can stop them at any time.</p>

<h2>Who we share it with</h2>
<p>We never sell personal information. We share it only with services that help us run the business, under contracts that require them to protect it:</p>
<ul>
<li>Supabase, which runs student and parent accounts (data stored in Ireland, in the EU).</li>
<li>Formspree, which delivers messages sent through our contact form.</li>
<li>Zoom, which we use for online lessons.</li>
<li>GitHub, which hosts this website, and Google Fonts, which supplies the site's typeface.</li>
<li>Our email, accounting and banking providers, and our accountant.</li>
</ul>
<p>We may also share information where the law requires it, or with children's services or the police where we believe a child may be at risk of harm.</p>

<h2>International transfers</h2>
<p>Some of these providers are based in, or can access data from, the United States or other countries outside the UK. Where that happens we rely on safeguards recognised under UK law, such as the UK–US data bridge or the UK International Data Transfer Addendum.</p>

<h2>How long we keep it</h2>
<ul>
<li>Enquiries that do not lead to lessons: up to 12 months.</li>
<li>Student, lesson and payment records: six years after the last lesson, to meet tax and legal requirements.</li>
<li>Accounts: until you delete the account or ask us to, or after two years without a log-in.</li>
<li>Safeguarding records: for as long as statutory guidance requires, which can be until the student reaches 25 or longer.</li>
</ul>

<h2>Your rights</h2>
<p>You have the right to ask for a copy of your information, to have it corrected, deleted or restricted, to object to how we use it, and to receive it in a portable form. Where we rely on your consent, you can withdraw it at any time. Parents and carers can usually exercise these rights for a child, though older children may make requests on their own behalf. We will reply within one month.</p>
<p>If you are unhappy with how we have handled your information, please tell us first. You can also complain to the Information Commissioner's Office at <a href="https://ico.org.uk/make-a-complaint/">ico.org.uk</a> or on 0303 123 1113.</p>

<h2>Keeping information secure</h2>
<p>We use reputable providers, strong passwords and two-step sign-in where available, and we limit who can see personal information. No online service is completely secure, so please keep your own account password private.</p>

<h2>Changes to this notice</h2>
<p>We may update this notice from time to time. The date at the top shows when it last changed.</p>
"""))

# ---------------------------------------------------------- website terms
PAGES.append(dict(
    slug="website-terms-of-use", short="Website terms of use", title="Website terms of use",
    desc="The terms that apply when you use mathstutor.co.uk, its question packs and student and parent accounts.",
    intro="The rules for using this website, its question packs and student and parent accounts.",
    body=f"""
<h2>About these terms</h2>
<p>mathstutor.co.uk is run by Maths Tutor Limited, registered in England and Wales (company number 17469182), whose registered office is shown on {CH}. By using the site you accept these terms. If you book lessons, our <a href="tuition-terms-and-conditions.html">tuition terms and conditions</a> apply as well.</p>

<h2>Using our materials</h2>
<p>Unless stated otherwise, the question packs, worked solutions, articles, diagrams and other material on this site belong to Maths Tutor Limited. Some questions are adapted from, or refer to, material owned by exam boards, which remains theirs.</p>
<p>You may view, download and print our material for your own study, or a student's study within your family. You may not sell it, republish it, upload it to another website or file-sharing service, or use it to run your own tuition or classes without our written permission.</p>
<p>Teachers are welcome to point students to the free packs by linking to this site.</p>

<h2>Accounts and members' packs</h2>
<ul>
<li>Please give accurate details when you register, and keep your password private.</li>
<li>Accounts are personal. Members' packs must not be shared with people who do not have their own access.</li>
<li>Students under 13 need a parent or carer's permission to create an account.</li>
<li>We may suspend or close an account that is misused, shared or used to copy our material.</li>
</ul>

<h2>Acceptable use</h2>
<p>You must not misuse the site, for example by trying to get around the members' area, introducing viruses, attempting to access our systems or data without permission, or sending abusive or unlawful content through our forms.</p>

<h2>Accuracy and availability</h2>
<p>We take care to make our solutions and articles accurate, but mistakes can happen. If you spot one, please tell us through our {CONTACT}. The site is provided free of charge and may sometimes be unavailable or change without notice. Material is for general study and does not replace a student's school, teacher or exam board guidance.</p>

<h2>Links to other websites</h2>
<p>We sometimes link to other websites, such as exam boards. We are not responsible for their content or how they handle your information.</p>

<h2>Our liability</h2>
<p>Nothing in these terms limits our liability for death or personal injury caused by our negligence, for fraud, or for anything else that cannot be limited by law. Otherwise, we are not liable for any loss arising from use of the free website or its material, including exam results. If you are a consumer, these terms do not affect your statutory rights.</p>

<h2>Law</h2>
<p>These terms are governed by the law of England and Wales, and the courts of England and Wales have jurisdiction. If you live elsewhere, you keep any protection given to you by the mandatory laws of your own country.</p>

<h2>Changes</h2>
<p>We may update these terms from time to time. The date at the top shows when they last changed.</p>
"""))

# --------------------------------------------------------- tuition terms
PAGES.append(dict(
    slug="tuition-terms-and-conditions", short="Tuition terms and conditions", title="Tuition terms and conditions",
    desc="Booking, payment, cancellation and refund terms for one-to-one lessons and group classes with Maths Tutor Limited.",
    intro="The terms for booking one-to-one lessons and group classes, including payment, cancellations and refunds.",
    body=f"""
<h2>1. Who these terms are between</h2>
<p>These terms are between Maths Tutor Limited, registered in England and Wales (company number 17469182), whose registered office is shown on {CH} (“we”, “us”), and the person who books lessons (“you”). Where the student is under 18, the booking must be made by a parent or carer, who is responsible for these terms. Lessons are taught by Surinder Sangha.</p>

<h2>2. Our lessons</h2>
<ul>
<li><strong>One-to-one lessons</strong> take place online on Zoom, or in person in Notting Hill, subject to availability.</li>
<li><strong>Group classes</strong> are small online classes on Zoom, run as courses of weekly sessions.</li>
</ul>
<p>We will teach with reasonable care and skill and tailor lessons to the student's course and exam board. Progress depends on many things, including the student's own work, so we cannot guarantee any particular grade or exam result.</p>

<h2>3. Booking</h2>
<p>A booking is confirmed when we confirm it to you in writing, usually by email. Please tell us when booking about anything that helps us teach the student well, such as access arrangements or medical needs relevant to lessons.</p>

<h2>4. Prices and payment</h2>
<ul>
<li>Current prices are on our <a href="contact.html">contact page</a> and will be confirmed when you book.</li>
<li>Lessons and courses are paid in advance, by the method we give you when booking.</li>
<li>If a payment is late, we may pause lessons until it is made.</li>
<li>We will give at least one month's notice of any price change. It will not affect lessons or courses you have already paid for.</li>
</ul>

<h2>5. Your right to cancel</h2>
<p>If you book online, by email or by phone, you have 14 days from the date we confirm your booking to cancel and receive a full refund, under the Consumer Contracts Regulations 2013. If you ask for lessons to start within those 14 days and then cancel, we will refund the payment minus the cost of lessons already given.</p>

<h2>6. Cancelling or moving a one-to-one lesson</h2>
<ul>
<li>If you give at least 24 hours' notice, we will move the lesson to another time or refund it.</li>
<li>With less than 24 hours' notice, or if the student does not attend, the lesson is charged in full. We will try to rearrange where we can, but cannot promise to.</li>
<li>If the student is late, the lesson will still end at its scheduled time.</li>
</ul>

<h2>7. Group classes</h2>
<ul>
<li>Group courses are booked and paid for by the course or block of sessions.</li>
<li>Places are limited, so missed sessions cannot be refunded or carried over, though we will share the work covered where we can.</li>
<li>After the 14-day cancellation period, you can leave a course by giving us notice before the next block starts. Blocks that have not started will be refunded.</li>
<li>We may combine or change the time of a group if numbers are too low, or cancel a course. If we cancel, you can choose a refund for the sessions not given or a place in another group.</li>
</ul>

<h2>8. If we cancel or are late</h2>
<p>If we need to cancel a lesson, we will give as much notice as possible and offer another time or a refund. If we start late, we will make up the time. We are not responsible for delays caused by events outside our control, but will always offer to rearrange.</p>

<h2>9. Online lessons</h2>
<p>For online lessons, the student needs a reliable internet connection, a device with a camera and microphone, and a quiet place to work. If a lesson is cut short by a problem at our end, we will make up the time. Lessons are not recorded unless this has been agreed in advance with the parent or carer, or with the student if they are 18 or over. Students must not record lessons.</p>

<h2>10. Conduct and safeguarding</h2>
<p>All lessons follow our <a href="safeguarding-and-student-code-of-conduct.html">safeguarding policy and student code of conduct</a>. We may end a lesson, or remove a student from a group, if the code of conduct is seriously or repeatedly broken. If we do, we will refund any future lessons already paid for.</p>

<h2>11. Materials</h2>
<p>Notes, question packs and other material we provide are for the student's own study and must not be shared or sold. See our <a href="website-terms-of-use.html">website terms of use</a>.</p>

<h2>12. Ending lessons</h2>
<p>You can stop one-to-one lessons at any time; any lessons paid for but not given will be refunded. We may end lessons with reasonable notice and will refund anything paid in advance for lessons not given.</p>

<h2>13. Our liability</h2>
<p>We are responsible for loss you suffer that is a foreseeable result of us breaking these terms or failing to use reasonable care and skill. Our total liability for any booking is limited to the amount you paid for it, except for death or personal injury caused by our negligence, fraud, or anything else that cannot be limited by law. These terms do not affect your statutory rights under the Consumer Rights Act 2015.</p>

<h2>14. Your information</h2>
<p>We use personal information as described in our <a href="privacy-notice.html">privacy notice</a>.</p>

<h2>15. Complaints and law</h2>
<p>If you are unhappy with anything, please contact us through our {CONTACT} and we will try to put it right. These terms are governed by the law of England and Wales, and the courts of England and Wales have jurisdiction. If you live outside the UK, you keep any protection given to you by the mandatory laws of your own country.</p>
"""))

# ----------------------------------------------------------- safeguarding
PAGES.append(dict(
    slug="safeguarding-and-student-code-of-conduct", short="Safeguarding and code of conduct",
    title="Safeguarding policy and student code of conduct",
    desc="How Maths Tutor Limited keeps students safe in online and in-person lessons, and the code of conduct for students.",
    intro="How we keep students safe in online and in-person lessons, how to raise a concern, and what we expect from students.",
    body="""
<div class="policy-callout">
<p><strong>If a child is in immediate danger, call 999.</strong></p>
<p>Worried about a child? Call the NSPCC helpline on 0808 800 5000. Children and young people can talk to Childline, free and in confidence, on 0800 1111 or at <a href="https://www.childline.org.uk">childline.org.uk</a>.</p>
</div>

<h2>Our commitment</h2>
<p>The welfare of every student comes first. We believe every child and young person should be kept safe from harm, whatever their age, background, disability, gender, race, religion or sexual orientation. This policy follows the government's guidance <em>Working Together to Safeguard Children</em> and applies to every lesson, online or in person, and to all contact with students.</p>

<h2>Safeguarding lead</h2>
<p>Our designated safeguarding lead is Surinder Sangha, who holds an enhanced DBS certificate. A copy is available on request. Safeguarding training is kept up to date.</p>

<h2>How lessons are kept safe</h2>
<ul>
<li>Lessons with students under 18 are arranged with a parent or carer, who has the lesson times and our contact details.</li>
<li>Online lessons take place on Zoom, using links sent only to the student and their parent or carer. Group classes use a waiting room, and only booked students are admitted.</li>
<li>Students should join online lessons from a shared or open space at home, such as a living room or kitchen, rather than a bedroom where possible. Parents and carers are welcome to look in at any time.</li>
<li>In-person lessons take place at an agreed location, and a parent or carer must know where and when the lesson is happening.</li>
<li>Lessons are not recorded unless this has been agreed in advance with the parent or carer.</li>
<li>Communication outside lessons is about lessons only, and goes through the parent or carer, or through email with the parent or carer copied in. We do not contact students through personal social media, private messaging apps or gaming platforms.</li>
<li>We never ask students to keep secrets, share personal photos or meet outside arranged lessons.</li>
</ul>

<h2>If a student tells us something worrying</h2>
<p>We will listen calmly, take it seriously and not promise to keep it secret. We will write down what was said as soon as possible, using the student's own words. If we believe a child is at risk of harm, we will contact the children's services team of the local council where the child lives, or the police in an emergency. We will usually tell the parent or carer, unless doing so could put the child at greater risk.</p>

<h2>Raising a concern</h2>
<p>If you are worried about a student's safety, or about anything that has happened during a lesson, please contact us straight away through our <a href="contact.html">contact form</a>, marked “Safeguarding”. If your concern is about Surinder Sangha, please contact the Local Authority Designated Officer (LADO) at the local council where the child lives. You can also call the NSPCC on 0808 800 5000.</p>

<h2>Records</h2>
<p>Safeguarding records are stored securely, separately from other records, and shared only with those who need to know in order to keep a child safe, as described in our <a href="privacy-notice.html">privacy notice</a>.</p>

<h2>Student code of conduct</h2>
<p>To make lessons safe, friendly and useful for everyone, we ask every student to:</p>
<ul>
<li>Be on time, with a pen, paper, calculator and any work that was set.</li>
<li>Be respectful and kind to the tutor and other students. Bullying, discrimination, offensive language or images are never acceptable.</li>
<li>Keep the camera on in online lessons where possible, be appropriately dressed and join from a suitable space.</li>
<li>Use the chat only for the lesson, and keep microphones muted in group classes unless speaking.</li>
<li>Never record, screenshot or share a lesson, or other students' names or faces.</li>
<li>Never share personal contact details or social media accounts with other students in a class.</li>
<li>Keep question packs and other material to themselves, as set out in our <a href="website-terms-of-use.html">website terms of use</a>.</li>
<li>Tell the tutor, or a parent or carer, if anything in a lesson makes them feel uncomfortable.</li>
</ul>

<h2>If the code of conduct is broken</h2>
<p>We will usually speak to the student first, and to the parent or carer if it continues. In a group class we may remove a student from the session. Serious or repeated breaches may mean the student can no longer attend, as set out in our <a href="tuition-terms-and-conditions.html">tuition terms and conditions</a>.</p>

<h2>Review</h2>
<p>We review this policy at least once a year, and after any safeguarding incident.</p>
"""))

# ---------------------------------------------------------------- cookies
PAGES.append(dict(
    slug="cookie-policy", short="Cookie policy", title="Cookie policy",
    desc="mathstutor.co.uk uses no analytics or advertising cookies. This policy explains the small amount of browser storage the site does use.",
    intro="We keep this simple: no analytics, no advertising and no tracking cookies.",
    body="""
<h2>What cookies are</h2>
<p>Cookies are small files a website saves in your browser. Similar technology, such as local storage, lets a site remember information on your device. The rules on using them are set by the Privacy and Electronic Communications Regulations.</p>

<h2>What this site uses</h2>
<ul>
<li><strong>Staying logged in:</strong> if you log in to a student or parent account, our account provider, Supabase, saves a sign-in token in your browser's local storage so you stay logged in as you move between pages. It is removed when you log out. This is strictly necessary for the account to work, so it does not need consent.</li>
</ul>
<p>That is the only information the site stores in your browser. We do not use analytics, advertising, social media or tracking cookies, so you will not see a cookie banner.</p>

<h2>Other services the site loads</h2>
<p>To show the page, your browser connects to the services that deliver it: GitHub, which hosts the site, and Google Fonts, which supplies the typeface. These connections share your IP address with those services, as any website visit does, but our site does not ask them to set cookies. When you send a message through the contact form, it is delivered by Formspree. See our <a href="privacy-notice.html">privacy notice</a> for more.</p>

<h2>Managing cookies</h2>
<p>You can delete cookies and site data or block them in your browser settings at any time. If you block local storage, you will not be able to stay logged in to an account.</p>

<h2>Changes</h2>
<p>If we ever add analytics or other non-essential cookies, we will update this policy and ask for your consent first.</p>
"""))

# ------------------------------------------------------ children's privacy
PAGES.append(dict(
    slug="childrens-privacy-notice", short="Children's privacy notice", title="Children's privacy notice",
    desc="A short, plain-English guide for students to what information mathstutor keeps about them and why.",
    intro="A short guide for students about the information we keep about you, why we keep it and what you can do.",
    body="""
<h2>Who we are</h2>
<p>We are Maths Tutor Limited, and your tutor is Surinder Sangha. We look after information about you so that we can teach you maths. The law says we must keep it safe and use it fairly.</p>

<h2>What we know about you</h2>
<ul>
<li>Your name and, if you have an account, your email address and course.</li>
<li>Your year group, exam board and what you would like help with.</li>
<li>Notes about your lessons, the work you have done and how you are getting on.</li>
<li>Anything you, or your parent or carer, tell us that helps us teach you, such as extra time in exams.</li>
</ul>

<h2>Why we keep it</h2>
<ul>
<li>To plan your lessons and set the right questions.</li>
<li>To let you and your parent or carer see your question packs.</li>
<li>To keep you safe.</li>
</ul>

<h2>Who we share it with</h2>
<p>We do not sell your information or give it to anyone to advertise to you. A few trusted companies help us run lessons and the website, like Zoom for online lessons and Supabase for your account. They must keep your information safe too.</p>
<p>Your parent or carer can see how you are getting on. If we were ever worried that you, or someone else, might be in danger, we might need to tell people whose job is to keep children safe. We would usually talk to you about this first.</p>

<h2>Your account</h2>
<p>If you are under 13, you need a parent or carer's permission to make an account. Keep your password secret, even from friends.</p>

<h2>What you can do</h2>
<ul>
<li>Ask to see the information we have about you.</li>
<li>Ask us to fix anything that is wrong.</li>
<li>Ask us to delete your information, though we sometimes have to keep records for a while by law.</li>
</ul>
<p>Just ask your parent or carer to contact us, or tell your tutor in a lesson.</p>

<h2>Worried about something?</h2>
<p>If anything during a lesson makes you feel uncomfortable, tell a parent, carer or another adult you trust. You can also talk to Childline, free and in confidence, on 0800 1111 or at <a href="https://www.childline.org.uk">childline.org.uk</a>.</p>
<p>Grown-ups can read the full <a href="privacy-notice.html">privacy notice</a>.</p>
"""))
