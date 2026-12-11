#!/usr/bin/env python3
"""Builds the Life Builders static site into ./site from the page content below."""
import os, html, pathlib
import forms_spec

SITE = pathlib.Path(__file__).parent / "site"
GIVE_URL = "https://givebutter.com/lifebuilders-give"
GIVEBUTTER_LIB = '<script async src="https://widgets.givebutter.com/latest.umd.cjs?acct=dvLoMdShHQYq7qEm&p=other"></script>'
GIVEBUTTER_FORM = '<givebutter-widget id="pdVNee"></givebutter-widget>'

NAV = [("", "Home"), ("about/", "Our Story"), ("mentorship/", "Mentorship"),
       ("story/", "Share Your Story")]


def page(path, title, description, body, active, head_extra=""):
    depth = path.count("/")
    root = "../" * depth
    if "@@FORM_" in body:
        for key in forms_spec.FORMS:
            body = body.replace(f"@@FORM_{key}@@", forms_spec.render(key))
        head_extra += f'\n<script defer src="{root}assets/js/forms.js"></script>'

    nav = "".join(
        f'<a href="{root}{href}"{" class=\"active\"" if href == active else ""}>{label}</a>'
        for href, label in NAV)
    out = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:image" content="https://lifebuilders.net/assets/img/og-image.jpg">
<link rel="icon" type="image/png" href="{root}assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Source+Serif+4:opsz,wght@8..60,700;8..60,900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}assets/css/site.css">
{head_extra}
</head>
<body>
<header class="site-header">
  <div class="wrap header-row">
    <a class="brand" href="{root}"><img src="{root}assets/img/shield.png" alt="" width="34" height="50"><span>Life Builders</span></a>
    <input type="checkbox" id="menu" class="menu-toggle" aria-label="Open menu">
    <label for="menu" class="menu-button" aria-hidden="true"><span></span><span></span><span></span></label>
    <nav class="site-nav">{nav}<a class="btn btn-gold btn-sm" href="{root}give/">Give</a></nav>
  </div>
</header>
<main>
{body.replace("{root}", root)}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <img class="footer-logo" src="{root}assets/img/logo-light.png" alt="Life Builders: Build the man. Strengthen the family. Change the legacy." width="220">
    </div>
    <div>
      <p class="eyebrow light">Explore</p>
      <ul class="footer-links">
        <li><a href="{root}about/">Our Story</a></li>
        <li><a href="{root}mentorship/">Mentorship</a></li>
        <li><a href="{root}story/">Share Your Story</a></li>
        <li><a href="{root}give/">Give</a></li>
        <li><a href="{root}contact/">Contact</a></li>
        <li><a href="{root}privacy/">Privacy</a></li>
      </ul>
    </div>
    <div>
      <p class="eyebrow light">Contact</p>
      <p>Fort Worth, Texas<br><a href="{root}contact/">Send us a message</a></p>
    </div>
  </div>
  <div class="wrap legal">
    <p>Life Builders is a ministry of Preston Woody Foundation Corporation, a 501(c)(3) public charity. Contributions are tax-deductible to the extent allowed by law.</p>
    <p>&copy; 2026 Preston Woody Foundation Corporation. Build the man. Strengthen the family. Change the legacy.</p>
  </div>
</footer>
<script>document.querySelectorAll('[data-until]').forEach(function(e){{if(new Date()>=new Date(e.dataset.until+'T00:00:00-06:00'))e.remove();}});</script>
</body>
</html>
"""
    dest = SITE / path / "index.html" if path else SITE / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(out)


PATHWAY = """
<section class="section alt" id="pathway">
  <div class="wrap">
    <p class="eyebrow center">What your gift builds</p>
    <h2 class="center">From reach to generational impact</h2>
    <p class="lede center narrow">One connected pathway. A message reaches a man. Truth roots him. Your gift opens the door. A mentor equips him. His family, and the generations after him, feel the difference.</p>
    <ol class="pathway">
      <li><span class="num">1</span><p class="eyebrow">Reach</p><p class="big">The Standard</p><p>A weekly podcast that gives men language for the drift and points them to a next step.</p></li>
      <li><span class="num">2</span><p class="eyebrow">Root</p><p class="big">Bible plan</p><p>A daily rhythm of 10 to 15 minutes in Scripture, so truth moves into everyday life.</p></li>
      <li><span class="num">3</span><p class="eyebrow">Open access</p><p class="big">Free mentorship</p><p>Partner gifts cover each man's 30 days, so cost never keeps him stuck.</p></li>
      <li><span class="num">4</span><p class="eyebrow">Equip</p><p class="big">Trained mentors</p><p>A mentor walks beside him, calls out the gold and builds a written plan with him.</p></li>
      <li><span class="num">5</span><p class="eyebrow">Multiply</p><p class="big">Generations</p><p>Stronger men strengthen marriages, children, churches and communities, and some go on to mentor the next man.</p></li>
    </ol>
  </div>
</section>
"""

PATHWAY_SIMPLE = """
<section class="section">
  <div class="wrap">
    <p class="eyebrow center">One connected pathway</p>
    <h2 class="center">From reach to generational impact</h2>
    <ol class="pathway pathway-simple">
      <li><span class="num">1</span><p class="eyebrow">Reach</p><p class="big">The Standard</p></li>
      <li><span class="num">2</span><p class="eyebrow">Root</p><p class="big">Bible plan</p></li>
      <li><span class="num">3</span><p class="eyebrow">Open access</p><p class="big">Free mentorship</p></li>
      <li><span class="num">4</span><p class="eyebrow">Equip</p><p class="big">Trained mentors</p></li>
      <li><span class="num">5</span><p class="eyebrow">Multiply</p><p class="big">Generations</p></li>
    </ol>
    <p class="center" style="margin-top:24px"><a class="text-link" href="{root}give/#pathway">See what your gift builds &rarr;</a></p>
  </div>
</section>
"""

GIVE_BAND = """
<section class="band navy band-photo" style="--photo:url('/assets/img/photos/fist.jpg')">
  <div class="wrap band-row">
    <div>
      <p class="eyebrow light">You see the vision</p>
      <h2>Help build the next man.</h2>
      <p>Your gift covers a man's mentorship, so cost never keeps him stuck. His family, and the generations after him, feel the difference.</p>
      <p class="yearend-note" data-until="2027-01-01">Give by Dec 31 for your gift to count toward 2026 taxes.</p>
    </div>
    <div class="band-actions"><a class="btn btn-gold" href="{root}give/">Give</a></div>
  </div>
</section>
"""

HOME = """
<section class="hero hero-photo" style="--photo:url('/assets/img/photos/men-praying.jpg')">
  <div class="wrap">
    <div class="hero-copy">
      <p class="eyebrow light">For men ready to stop drifting</p>
      <h1>Build the man. Strengthen the family. Change the legacy.</h1>
      <p class="hero-lede">You weren't made to drift. Life Builders pairs men with a mentor and a daily Bible rhythm for 30 days, free, because partners cover the cost.</p>
      <div class="actions">
        <a class="btn btn-gold" href="{root}mentorship/">Apply for mentorship</a>
        <a class="btn btn-outline" href="{root}give/">Become a partner</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Why we exist</p>
      <h2>Drifting men create broken families.</h2>
    </div>
    <div>
      <p>Men are increasingly isolated, lacking mentors, drifting without purpose, and struggling to lead themselves, their families and their communities. The result is fractured homes, fatherlessness, addiction, loneliness, and cycles that pass from one generation to the next.</p>
      <p>Maybe that's you: present, but distracted. Responsible, but drifting. You love your family, but there's no one you'd call about it.</p>
      <p>Many men want help. Cost keeps them from it. Life Builders exists to change that.</p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap two-col media-row">
    <img class="section-photo guide-photo" src="{root}assets/img/photos/preston-saints.jpg" alt="Preston Woody, founder of Life Builders" loading="lazy">
    <div>
      <p class="eyebrow">Why Life Builders</p>
      <h2>We've walked this road. We'll walk it with you.</h2>
      <blockquote class="guide-quote">"Transformation begins with information, but takes root when a man has another man who can call out the gold nobody else sees."<cite>Preston Woody, Founder</cite></blockquote>
      <p>Preston has read the Bible ten times in ten years and has coached men since 2020. Every mentor is trained to walk with men. Life Builders is a 501(c)(3) ministry, and every gift is managed with integrity.</p>
      <p class="guide-proof">"He's direct, he's honest, and he cares enough to hold you to a higher standard." <span>Brady Rector, pastor and professor</span></p>
      <a class="text-link" href="{root}about/">Read the founder's story &rarr;</a>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="eyebrow center">Two ways to step in</p>
    <h2 class="center">Every man we build takes courage and a partner.</h2>
    <div class="two-paths">
      <article class="path-card">
        <p class="eyebrow">If you're ready to stop drifting</p>
        <h3>Three steps. Thirty days.</h3>
        <ol>
          <li><b>Apply.</b> Tell us where you are. It takes about ten minutes, and it's free.</li>
          <li><b>Meet your mentor.</b> Build a 30-day plan together, with a short daily Bible reading.</li>
          <li><b>Lead your family.</b> Show up present, rooted and clear on where you're going.</li>
        </ol>
        <a class="btn btn-gold" href="{root}mentorship/">Apply for mentorship</a>
      </article>
      <article class="path-card">
        <p class="eyebrow">If you see the vision</p>
        <h3>Three steps. One man changed.</h3>
        <ol>
          <li><b>Give.</b> Once or monthly, online, by check, or from stock or an IRA.</li>
          <li><b>We match a man with a mentor.</b> Your gift covers his 30 days, so cost never keeps him stuck.</li>
          <li><b>See what you built.</b> Updates show you the men, families and stories your giving made possible.</li>
        </ol>
        <a class="btn btn-navy" href="{root}give/">Become a partner</a>
      </article>
    </div>
  </div>
</section>
""" + PATHWAY_SIMPLE + """
<section class="section alt">
  <div class="wrap">
    <p class="eyebrow center">What we do</p>
    <h2 class="center">Three ways we build men</h2>
    <div class="cards three">
      <article class="card">
        <p class="eyebrow">The Standard Podcast</p>
        <h3>A message that gives language to the drift</h3>
        <p>The Standard with Preston Woody brings practical, faith-based teaching on life, leadership, marriage and growth to men wherever they listen.</p>
      </article>
      <article class="card">
        <p class="eyebrow">Bible Experience</p>
        <h3>Truth that becomes a daily rhythm</h3>
        <p>A reading and listening plan built to help men experience the entire Bible, ten to fifteen minutes a day, and live what they read.</p>
      </article>
      <article class="card">
        <p class="eyebrow">Mentorship</p>
        <h3>A mentor who walks beside him</h3>
        <p>A trained mentor walks with you for 30 days. It's free once your application is approved.</p>
        <a class="text-link" href="{root}mentorship/">How mentorship works &rarr;</a>
      </article>
    </div>
  </div>
</section>

<section class="photo-strip" aria-label="Men at a Life Builders gathering">
  <img src="{root}assets/img/photos/conversation.jpg" alt="A man speaking during a small-group conversation" loading="lazy">
  <img src="{root}assets/img/photos/david.jpg" alt="A man praying with his hand on his heart" loading="lazy">
  <img src="{root}assets/img/photos/reading.jpg" alt="A man holding an open notebook, listening" loading="lazy">
</section>

<section class="section">
  <div class="wrap">
    <p class="eyebrow center">One man's journey</p>
    <h2 class="center">How one man moves from drift to generational impact</h2>
    <p class="lede center narrow">Meet Daniel: 38, husband, father of two. Present, but distracted. Responsible, but drifting. Ready for change, but unsure where to begin.</p>
    <ol class="journey">
      <li><p class="eyebrow">1 &middot; Hears</p><h3>The message</h3><p>The Standard gives language to his drift. "I don't have to stay here."</p></li>
      <li><p class="eyebrow">2 &middot; Roots</p><h3>In truth</h3><p>The Bible plan moves truth into his daily rhythm.</p></li>
      <li><p class="eyebrow">3 &middot; Responds</p><h3>Takes ownership</h3><p>He applies for mentorship.</p></li>
      <li><p class="eyebrow">4 &middot; Accesses</p><h3>A path forward</h3><p>Partners cover his 30 days. A mentor walks beside him.</p></li>
      <li><p class="eyebrow">5 &middot; Transforms</p><h3>Becomes a leader</h3><p>Faith and discipline deepen. His family sees the change.</p></li>
    </ol>
    <p class="lede center narrow" style="margin-top:28px">Every Daniel takes two people: a man with the courage to apply, and a partner who sees what he could become and covers the cost.</p>
    <p class="fineprint center">Daniel is an illustration. Your story can follow the same path.</p>
  </div>
</section>

<section class="section alt standard">
  <div class="wrap two-col media-row">
    <a class="standard-cover" href="https://podcasts.apple.com/podcast/id6783501774" target="_blank" rel="noopener"><img src="{root}assets/img/photos/the-standard.jpg" alt="The Standard with Preston Woody podcast cover" width="450" height="450" loading="lazy"></a>
    <div>
      <p class="eyebrow">Not ready to apply? Start here</p>
      <h2>Where it starts for most men.</h2>
      <p>The Standard is a weekly podcast that asks the questions most men never get asked. Preston sits down with leaders, entrepreneurs and builders for honest conversations about faith, marriage, work, purpose and the discipline it takes to grow.</p>
      <p>It's the front door to Life Builders. A man hears something that names what he's been carrying. Then he has somewhere to take it: a daily Bible rhythm, and a mentor who walks the road with him.</p>
      <p class="episode-pick"><span class="eyebrow">Featured episode</span>Episode 13: This Doctor Rewired His Mind to Delete Insecurity, with Dr. Alan Pickering</p>
      <div class="actions">
        <a class="btn btn-navy" href="https://podcasts.apple.com/us/podcast/13-this-doctor-rewired-his-mind-to-delete-insecurity/id6783501774?i=1000806261002" target="_blank" rel="noopener">Listen on Apple Podcasts</a>
        <a class="btn btn-navy" href="https://open.spotify.com/episode/4nWbvzISINAYphRMboVesP" target="_blank" rel="noopener">Listen on Spotify</a>
        <a class="btn btn-ghost-navy" href="{root}story/">Has it helped you? Tell us</a>
      </div>
    </div>
  </div>
</section>
""" + GIVE_BAND

ABOUT = """
<section class="page-hero">
  <div class="wrap narrow">
    <p class="eyebrow light">Our story</p>
    <h1>It started with a man, a Bible, and every morning before sunrise.</h1>
  </div>
</section>

<section class="section">
  <div class="wrap founder">
    <figure class="founder-photo"><img src="{root}assets/img/photos/preston-saints.jpg" alt="Preston Woody, founder of Life Builders, at a Saints Crown gathering" width="733" height="1100" loading="lazy"></figure>
    <div class="prose">
    <p>Ten years ago I spent my final days with my grandfather, Wayne Woody. Each morning he rose before the sun, opened his Bible and read. When I asked him how he chose what to read each day, he told me he had read through the Bible more than 120 times. That shook me to my core.</p>
    <p>When he was young, he started reading it through each year, just ten to fifteen minutes first thing each morning. I committed to him that I would do the same. Ten years, a marriage, three businesses and three kids later, I have read the Bible ten times in four different versions. That daily discipline gave me the capacity to build a life dedicated to helping others do the same.</p>
    <p>In 2020 I became a coach, and I learned that transformation begins with information but takes root when a man has another man who can call out the gold nobody else sees and build a vision that outlasts life's hardest trials.</p>
    <p>My dream is to see 100,000 men experience the entire Bible at a time when most men are handing their thinking to someone, or something, else. I believe this work can create generational impact and give any man a shot at changing his legacy.</p>
    <p class="signature">Preston Woody<br><span>Founder and President</span></p>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Our mission</p>
      <h2>Build men. Strengthen families. Change generations.</h2>
    </div>
    <div>
      <p>Life Builders builds men, strengthens families and changes generations through mentorship, education, leadership development and charitable support.</p>
      <p>We remove financial barriers so men can access life-changing resources and experiences regardless of their ability to pay.</p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="eyebrow center">Where we're going</p>
    <h2 class="center">The next ten years</h2>
    <div class="cards three">
      <article class="card stat"><p class="eyebrow">The Standard Podcast</p><p class="big">3 million</p><p>people reached with the message</p></article>
      <article class="card stat"><p class="eyebrow">Bible Experience</p><p class="big">100,000</p><p>men who experience the whole Bible</p></article>
      <article class="card stat"><p class="eyebrow">Mentorship</p><p class="big">1,000</p><p>men mentored, free of cost</p></article>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap narrow">
    <p class="eyebrow">Stewardship</p>
    <h2>Every gift is managed with integrity.</h2>
    <p>Life Builders is a ministry of Preston Woody Foundation Corporation, a recognized 501(c)(3) public charity. Financial stewardship, accountability and measurable impact are foundational commitments. Unless agreed otherwise in writing, gifts support the overall charitable mission and go where they can do the most mission-aligned good.</p>
  </div>
</section>
""" + GIVE_BAND

MENTORSHIP = """
<section class="page-hero">
  <div class="wrap narrow">
    <p class="eyebrow light">Mentorship</p>
    <h1>You weren't meant to build alone.</h1>
    <p class="hero-lede">A 30-day mentorship that pairs you with a trained mentor who walks beside you, calls out what's possible, and helps you lead yourself and your family well.</p>
    <div class="actions"><a class="btn btn-gold" href="#apply">Apply now</a></div>
    <p class="hero-note">Apply by Jan 31, 2027 and you're entered to win a free 30-minute coaching session with Preston Woody. <a href="#drawing-rules">Rules</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cards three">
      <article class="card"><p class="eyebrow">30 days</p><h3>Focused and finite</h3><p>A clear first season with a written plan, so the growth lasts after the 30 days end.</p></article>
      <article class="card"><p class="eyebrow">Virtual</p><h3>Wherever you are</h3><p>You meet with your mentor online, so distance and schedule don't keep you out.</p></article>
      <article class="card"><p class="eyebrow">Free to you</p><h3>Covered for you</h3><p>Once your application is approved, your mentorship is fully sponsored. Cost should never be the reason a man stays stuck.</p></article>
    </div>
  </div>
</section>

<section class="section alt">
  <div class="wrap two-col">
    <div>
      <p class="eyebrow">Who it's for</p>
      <h2>Men who are ready to stop drifting.</h2>
      <img class="section-photo" src="{root}assets/img/photos/fireside.jpg" alt="A man smiling during a conversation by the fireplace" loading="lazy">
    </div>
    <div>
      <p>Husbands, fathers and leaders who are present but distracted, responsible but drifting, and ready for change but unsure where to begin.</p>
      <p>You don't need to have it figured out. You need to be honest about where you are and willing to do the work.</p>
      <p><b>This is Bible-based mentorship.</b> You don't have to call yourself a Christian to apply. You do need to be willing to read Scripture each day and talk about it with your mentor.</p>
    </div>
  </div>
</section>

<section class="section saints">
  <div class="wrap two-col media-row">
    <div>
      <p class="eyebrow">Mentors from the Saints Crown community</p>
      <h2>You get a brotherhood, not just a mentor.</h2>
    </div>
    <div>
      <p>Your mentor comes from Saints Crown, a faith-based coaching community where men find brotherhood and experience breakthroughs. Your 30 days are built on three pillars: Faith, Family and Fitness.</p>
      <p><a class="text-link" href="https://saintscrown.com" target="_blank" rel="noopener">Learn about Saints Crown &rarr;</a></p>
    </div>
  </div>
</section>

<section class="photo-strip" aria-label="A Saints Crown gathering">
  <img src="{root}assets/img/photos/whiteboard.jpg" alt="Preston Woody teaching at a whiteboard at a Saints Crown gathering" loading="lazy">
  <img src="{root}assets/img/photos/nick-saints.jpg" alt="A man listening during a Saints Crown small-group conversation" loading="lazy">
  <img src="{root}assets/img/photos/preston-pointing.jpg" alt="Preston Woody and a participant smiling at the camera" loading="lazy">
</section>

<section class="section">
  <div class="wrap">
    <p class="eyebrow center">How it works</p>
    <h2 class="center">Four steps</h2>
    <ol class="steps">
      <li><span class="num">1</span><h3>Apply</h3><p>Tell us where you are and where you want to go. It takes about ten minutes.</p></li>
      <li><span class="num">2</span><h3>Review</h3><p>Our team reads every application and follows up personally.</p></li>
      <li><span class="num">3</span><h3>Match</h3><p>Approved men are matched with a trained mentor.</p></li>
      <li><span class="num">4</span><h3>Meet</h3><p>Your first virtual meeting sets your 30-day plan.</p></li>
    </ol>
    <p class="after-30"><b>After your 30 days:</b> you keep your written plan, and your mentor walks you through free next steps to keep growing.</p>
    <figure class="testimonial has-video">
      <video class="testimonial-video" controls playsinline preload="none" poster="../assets/video/brady-rector-poster.jpg" aria-label="Brady Rector shares his story">
        <source src="../assets/video/brady-rector.mp4" type="video/mp4">
      </video>
      <div class="testimonial-body">
      <p class="eyebrow">What coaching can do</p>
      <blockquote>
        <p>"Before I started working with Preston, I had just suddenly lost my job. I was stuck in my own head, overwhelmed by too many options and no clear direction. Within just a few conversations, Preston helped me strip away the distractions, narrow down my options, and build a concrete roadmap with real deadlines to pivot into a new field."</p>
        <p>"Since working with him, I'm way more grounded and clear on my calling and where I'm headed. I've got the confidence to take real risks, and I'm not trying to carry it all alone."</p>
      </blockquote>
      <figcaption><b>Brady Rector</b>, pastor, church leader and professor, coached by Life Builders founder Preston Woody</figcaption>
      </div>
    </figure>
  </div>
</section>

<section class="section alt" id="apply">
  <div class="wrap narrow">
    <p class="eyebrow center">Apply</p>
    <h2 class="center">Start your application</h2>
    @@FORM_mentor@@
    <p class="fineprint center">Questions first? <a href="{root}contact/">Send us a message</a>.</p>
    <div class="drawing-rules" id="drawing-rules">
      <h3>Drawing rules</h3>
      <p>No donation or purchase is necessary to enter or win. Open to men 18 and older who live in the United States. To enter, submit a complete mentorship application between Dec 2, 2026 and Jan 31, 2027 at 11:59 pm Central. One entry per person. Every complete application counts, whether or not it is approved.</p>
      <p>One winner is drawn at random from all entries and told by email by Feb 7, 2027. If the winner doesn't reply within 14 days, we may draw another. The prize is one free 30-minute virtual coaching session with Preston Woody. It carries no obligation to buy anything and can't be exchanged for cash. Odds depend on the number of entries. Sponsored by Life Builders, a ministry of Preston Woody Foundation Corporation. Void where prohibited.</p>
    </div>
  </div>
</section>
"""

STORY = """
<section class="page-hero">
  <div class="wrap narrow">
    <p class="eyebrow light">Share your story</p>
    <h1>Has The Standard helped you? Tell us.</h1>
    <p class="hero-lede">Your story shows other men what's possible. It takes about five minutes.</p>
    <div class="actions"><a class="btn btn-gold" href="#share">Share your story</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="cards three">
      <article class="card"><p class="eyebrow">Where you were</p><h3>Before</h3><p>What were you facing when you started listening?</p></article>
      <article class="card"><p class="eyebrow">What changed</p><h3>The turn</h3><p>Which message, idea or moment made a difference?</p></article>
      <article class="card"><p class="eyebrow">Where you are</p><h3>Now</h3><p>What's different in you, your marriage, your family or your work?</p></article>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap two-col media-row">
    <img class="section-photo" src="{root}assets/img/photos/notebook.jpg" alt="A man writing in a notebook during a gathering" loading="lazy">
    <div>
      <p class="eyebrow">It starts with honesty</p>
      <h2>You don't need a perfect story.</h2>
      <p>Most men start by writing down what they've never said out loud. If something you heard on The Standard helped you take that step, your story can help the next man take his.</p>
    </div>
  </div>
</section>

<section class="section alt" id="share">
  <div class="wrap narrow">
    <p class="eyebrow center">Your story</p>
    <h2 class="center">Share it here</h2>
    @@FORM_story@@
    <p class="fineprint center">Your story stays private. We will never share it publicly without your separate permission.</p>
  </div>
</section>

<section class="section">
  <div class="wrap narrow">
    <p class="eyebrow">Stories</p>
    <h2>Stories from the work</h2>
    <p>As men share how God is changing their lives, we'll tell those stories here, always with their permission.</p>
  </div>
</section>
"""

GIVE = f"""
<section class="page-hero hero-photo center-photo" style="--photo:url('/assets/img/photos/preston-teaching-wide.jpg')">
  <div class="wrap narrow">
    <p class="eyebrow light">Give</p>
    <h1>Build the man. Strengthen the family. Change the legacy.</h1>
    <p class="hero-lede">Your gift removes the financial barrier for men who are ready to change. One-time, monthly and multi-year gifts are all welcome.</p>
    <div class="actions"><a class="btn btn-gold" href="#give-now">Give now</a></div>
  </div>
</section>
""" + PATHWAY + f"""
<section class="section" id="give-now">
  <div class="wrap narrow">
    <p class="eyebrow center">Give now</p>
    <h2 class="center">Give securely, right here</h2>
    <p class="lede center">Choose one-time or monthly. Every gift is tax-deductible and receipted by email.</p>
    <p class="yearend-callout" data-until="2027-01-01"><b>Year-end giving:</b> online gifts made by Dec 31 count toward your 2026 taxes. Mailing a check? Make sure it's postmarked by Dec 31.</p>
    <div class="give-embed">{GIVEBUTTER_FORM}</div>
    <p class="fineprint center">Trouble loading the form? <a href="{GIVE_URL}" target="_blank" rel="noopener">Give on our secure GiveButter page</a>.</p>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <p class="eyebrow center">Monthly impact partners</p>
    <h2 class="center">Give every month</h2>
    <div class="tiers">
      <div class="tier"><p class="big">$50</p><p class="eyebrow">Open the Door</p><p>$600 a year</p></div>
      <div class="tier featured"><p class="big">$100</p><p class="eyebrow">Build a Man</p><p>$1,200 a year</p><p class="tag">Recommended start</p></div>
      <div class="tier"><p class="big">$250</p><p class="eyebrow">Strengthen a Family</p><p>$3,000 a year</p></div>
      <div class="tier"><p class="big">$500</p><p class="eyebrow">Change a Legacy</p><p>$6,000 a year</p></div>
      <div class="tier"><p class="big">$1,000</p><p class="eyebrow">Build the Future</p><p>$12,000 a year</p></div>
    </div>
    <p class="center"><a class="btn btn-navy" href="#give-now">Become a monthly partner</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="eyebrow center">Founding partners</p>
    <h2 class="center">Major gifts</h2>
    <p class="lede center narrow">Founding partners give the launch capital that lets Life Builders serve men for years to come. Gifts can be made at once or over a monthly, quarterly, annual or multi-year schedule.</p>
    <div class="tiers four">
      <div class="tier"><p class="big">$15,000</p><p class="eyebrow">Mission Builder</p></div>
      <div class="tier"><p class="big">$25,000</p><p class="eyebrow">Impact Partner</p></div>
      <div class="tier"><p class="big">$50,000</p><p class="eyebrow">Legacy Builder</p></div>
      <div class="tier"><p class="big">$100,000</p><p class="eyebrow">Founding Vision Partner</p></div>
    </div>
    <p class="center"><a class="btn btn-navy" href="../contact/">Start a conversation</a></p>
  </div>
</section>

<section class="section alt">
  <div class="wrap">
    <p class="eyebrow center">Ways to give</p>
    <h2 class="center">Give generously. Give wisely.</h2>
    <div class="cards three">
      <article class="card"><h3>Online</h3><p>One-time or recurring gifts through our secure giving page.</p><a class="text-link" href="#give-now">Give now &rarr;</a></article>
      <article class="card"><h3>Check, ACH or wire</h3><p>Make checks payable to Preston Woody Foundation Corporation, memo Life Builders. <a href="../contact/">Send us a message</a> for the mailing address or secure bank instructions.</p></article>
      <article class="card"><h3>Stock, IRA or donor-advised fund</h3><p>Appreciated stock, an IRA charitable distribution or a DAF grant can stretch your gift. <a href="../contact/">Contact us</a> before you sell or withdraw.</p></article>
    </div>
    <p class="fineprint center">This page is general information, not tax advice. Please talk with your own tax advisor. Contributions are deductible to the extent allowed by law.</p>
  </div>
</section>
"""


CONTACT = """
<section class="page-hero">
  <div class="wrap narrow">
    <p class="eyebrow light">Contact</p>
    <h1>Let's talk.</h1>
    <p class="hero-lede">Questions about mentorship, giving or the podcast? Send us a message and someone from our team will get back to you.</p>
  </div>
</section>

<section class="section">
  <div class="wrap narrow">
    @@FORM_contact@@
  </div>
</section>
"""

PRIVACY = """
<section class="page-hero">
  <div class="wrap narrow">
    <p class="eyebrow light">Privacy</p>
    <h1>Your information stays with us.</h1>
    <p class="hero-lede">What we collect, why we collect it, and what we will never do with it.</p>
  </div>
</section>

<section class="section">
  <div class="wrap narrow prose">
    <h2>Who we are</h2>
    <p>Life Builders is a ministry of Preston Woody Foundation Corporation, a 501(c)(3) public charity based in Fort Worth, Texas.</p>

    <h2>What we collect</h2>
    <p>Only what you choose to tell us in our forms: your name, email, phone, city and your answers. That includes the mentorship application, the Share Your Story form and the contact form.</p>
    <p>Gifts are processed by GiveButter. We receive your name, email and gift details so we can thank you and send your receipt. We never see your card or bank numbers.</p>

    <h2>How we use it</h2>
    <ul>
      <li>To review your mentorship application, follow up with you and match you with a mentor.</li>
      <li>To read and respond to your story or message.</li>
      <li>To send receipts and occasional updates to donors. You can unsubscribe at any time.</li>
    </ul>
    <p>Your story is never shared publicly without your separate permission.</p>

    <h2>Who sees it</h2>
    <p>Only the Life Builders team and, if you join mentorship, the mentor you are matched with. Your answers are stored securely in Google Workspace. <strong>We never sell, rent or trade your information.</strong></p>

    <h2>Cookies</h2>
    <p>This site does not use advertising or tracking cookies. The giving form on our Give page is provided by GiveButter, which may use cookies to process your gift.</p>

    <h2>Your choices</h2>
    <p>You can ask us to see, correct or delete your information at any time. <a href="{root}contact/">Send us a message</a> and we will take care of it.</p>

    <h2>Important</h2>
    <p>Mentorship is for men 18 and older. Life Builders mentorship is not counseling or therapy. If you are in crisis, call or text 988 (Suicide &amp; Crisis Lifeline).</p>

    <p class="fineprint">Last updated November 30, 2026.</p>
  </div>
</section>
"""

page("", "Life Builders | Build the man. Strengthen the family. Change the legacy.",
     "Life Builders helps men root their lives in Scripture, find a mentor, and lead their families well, and removes the cost barrier so any man can start.", HOME, "")
page("about/", "Our Story | Life Builders", "The story behind Life Builders and its founder, Preston Woody.", ABOUT, "about/")
page("mentorship/", "Mentorship | Life Builders", "A free, sponsored 30-day virtual mentorship for men ready to stop drifting.", MENTORSHIP, "mentorship/")
page("story/", "Share Your Story | Life Builders", "Has The Standard podcast helped you? Share your story with Life Builders.", STORY, "story/")
page("contact/", "Contact | Life Builders", "Send Life Builders a message.", CONTACT, "contact/")
page("give/", "Give | Life Builders", "Support Life Builders with a one-time, monthly or founding partner gift.", GIVE, "give/", head_extra=GIVEBUTTER_LIB)
page("privacy/", "Privacy | Life Builders", "How Life Builders collects, uses and protects your information.", PRIVACY, "privacy/")
(SITE / "CNAME").write_text("lifebuilders.net\n")
(SITE / ".nojekyll").write_text("")
_pages = ["", "about/", "mentorship/", "story/", "give/", "contact/", "privacy/"]
(SITE / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: https://lifebuilders.net/sitemap.xml\n")
(SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>https://lifebuilders.net/{p}</loc></url>\n" for p in _pages) + "</urlset>\n")
print("built")
