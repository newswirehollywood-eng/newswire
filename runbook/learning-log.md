# TERRY'S LEARNING LOG

Plain-English lessons from the work we do together. Each one is short. Reread them
any time. New ones get added at the bottom as they come up.

---

## 1. The page you edit and the machine that writes the page

**The comparison:** a bakery's recipe card versus the loaf. If you fix the loaf, the
next batch comes out the old way. Fix the card and every loaf is right.

**What it means here:** most pages on our sites are written by a program every
half hour from a set of instructions (`wire.py` on Newswire, `render_site.py` on
Gospel). Those are the recipe cards. The `.html` files are the loaves.

**What went wrong:** on the CDC pages I fixed the loaf. Thirty minutes later the
program baked a fresh one and my fix vanished. The fix has to go into the recipe.

**The word:** *source* is the recipe. *Output* or *generated* is the loaf.

## 2. Draft versus live: branches and main

**The comparison:** a Word document you are still editing versus the one you have
sent to the printer.

**What it means here:** a *branch* is a private draft copy of the whole site. *main*
is the published version, the only one the world sees. *Merging* is sending the
draft to the printer. That is why we could show you the Freda Payne review privately
and only publish it when you said go.

## 3. Why a photo gets its face cut off

**The comparison:** a tall picture pushed into a wide frame, like fitting a portrait
into a letterbox. Something has to be trimmed.

**What it means here:** the front page shows photos in a wide banner and trims from
the middle. Her face was near the top, so it went. The fix was a wide crop with her
face inside it, plus a setting called a *focal point* that says which part of the
photo to protect.

**The word:** *cropping* is trimming a picture to fit a frame. `object-fit: cover`
is the instruction that says fill the frame and trim the rest.

## 4. Linking to a photo versus copying it

**The comparison:** pointing at a painting in a museum versus taking it home.

**What it means here:** for wire stories we point at the publisher's own photo and
print their name under it. We do not copy it onto our server. That keeps us on the
right side of copyright, and it is why every wire photo now says "Photo: [outlet]".
The word for pointing at someone else's file is *hotlinking*.

## 5. Telling Google and Bing you exist

**The comparison:** handing the post office a change-of-address card instead of
waiting for the mail to find you.

**What it means here:** a *sitemap* is a list of every page on your site, handed to
search engines. A *news sitemap* is the same list for fresh stories only, which is
what Google News reads. *IndexNow* is a shortcut that tells Bing and others the
moment a page changes. None of these can promise a ranking. They only make sure
you are found.

## 6. Testing with a pretend internet

**The comparison:** a fire drill. You practise with a fake fire so the real one goes
right.

**What it means here:** my workspace cannot reach the live internet. So when I wrote
the code that hunts for missing photos, I tested it against a pretend internet that
I controlled, with a good page, a bare page and a YouTube link. It passed every case
before it ever touched a real website. That is called a *test with a stand-in*, or
a *mock*.

## 7. Two kinds of robots read your website

**The comparison:** a librarian versus a ghostwriter. The librarian reads your book so
she can send readers to it. The ghostwriter reads it to learn your style and write
his own.

**What it means here:** AI companies send two kinds of crawlers (robots that read
websites). A *search crawler*, like ChatGPT's OAI-SearchBot, reads our stories so it
can quote them and link back to us; that brings readers. A *training crawler* reads
them to teach an AI model; that brings nothing unless we're paid. A small file on
each site called robots.txt tells each robot "come in" or "stay out." We let the
librarians in and keep the ghostwriters out until someone pays for our archive.

## The doorman (robots.txt)
Every site has a small file called robots.txt. Think of it as the doorman's list: it tells search engines and AI robots which doors are open. We wrote ChatGPT's, Perplexity's and Claude's search robots onto the list by name, so when someone asks an AI a question, our stories can be read, quoted and linked. Without the list, some robots stay polite and walk away.

## Nov 4, 2026 — Search Console is the front door to Google

The websites were built for Google but never formally introduced. Search Console is the introduction: you prove you own the site (a small file Google gives you, placed on the site), then hand Google the sitemap, which is the table of contents. After that Google reads every new story on its own, and Search Console shows what people searched to find us. One file can verify several sites when the same Google account owns them, which is why HNA and HTA verified in a minute.

## Nov 5, 2026 — The key and the lock

The social auto-poster works like a valet: Meta gave our app a key (the access token) that can only do the jobs Terry approved, which are posting to his Pages and Instagram. The key lives in GitHub Secrets, a locked box the robot can open but nobody can read, not even in the code. Never paste a key into chat or a screenshot: anyone holding it can post as the brand until it is replaced.

## Media alert vs. press release (Nov 5, 2026 — AGFF 2026)
A media alert is an invitation for reporters: who, what, when, where, photo moments, how to get credentials. It goes out the day before or the morning of an event, because assignment desks plan their crews then. A press release is a finished story, and its best moment is after the event (the winners release). Sending a long release the night before gets skimmed and skipped; the alert gets a camera crew sent.
## Nov 5, 2026 — A web page can't keep a sign-up sheet by itself

Our sites are like printed posters: anyone can read them, but nobody can write on them. So a registration form needs a mail carrier, a small free service (FormSubmit) that takes what someone typed and emails it to the inbox. The first time it's used, it emails a one-time "Activate" button to the inbox owner. Until that's clicked, registrations go nowhere.

## Nov 5, 2026 — A homepage that cleans itself
Terry's rule: old stories don't sit on the front page. wire.py now has one number, HOME_OURS_DAYS = 5. Our stories ride the homepage for five days after their date, then step off on their own and live on their section page, same link. Like a shop window that changes itself every few days, while the stockroom keeps everything. Without it, a September story (Freda Payne) was still in the window in November.

## Nov 5, 2026 — The supplier wins, not the gold miner
In a gold rush the people who sold shovels got rich more reliably than the miners. Goldman Sachs says only about 4% of creators earn over $100K a year, but the agencies around them (Whalar, about $110M revenue) keep a slice of every deal. That slice is called margin: the gap between what the brand pays and what the creator gets. PR STARPOWER's play is to be the shovel seller: access, deals and paperwork, with a written term sheet every time we give something away.

## Nov 5, 2026 — The distribution receipt
Paid wires (PR Newswire, Business Wire) hand you a receipt after every release: where it went, when, and who picked it up. We now make our own for free. It lists what we published, every segment we emailed, the message ID Gmail gave each send (proof it left), what still needs a web form or a phone call, and a blank pickup log to fill in as stories run. Full receipt with addresses lives in Drive (private); the public repo only notes that it exists.

## Nov 5, 2026 — Why "from PR STARPOWER" needs a seal (SPF, DKIM, DMARC)
info@prstarpower.com only forwards; it has no mailbox, so it cannot officially send. Email that claims to be from a domain without proof gets spammed. The proof is three settings on the domain, like a notarized letterhead: SPF (who may send for us), DKIM (a tamper-proof signature on each email), DMARC (what inboxes do with fakes). Until prstarpower.com has a real mailbox (Zoho free, or Google Workspace ~$7/user/month) and those three records, we send from Gmail with the display name "Terry Bryant | PR STARPOWER" and Reply-To info@prstarpower.com. Google vouches for the sending; replies still reach PR STARPOWER.

## Nov 5, 2026 — Which source wins when the client contradicts itself
A small festival sends different facts from different people. The pro rule: rank the sources and write the ranking down. For AGFF: (1) the founder's official run of show today, (2) Carole's one-sheet from yesterday, (3) older flyers and websites. A newer, higher source overrides an older one. Anything unconfirmed (Mayor Karen Bass) stays off the public page until confirmed, because one wrong VIP name costs more credibility than ten right ones earn.

## Nov 5, 2026 — Computers match names letter for letter
The auto-poster finds each brand's Facebook Page by name. We told it to look for "pr starpower", but the Page is named "PRstarpower", with no space. To a person those are the same; to a computer they are different, so it found no Page. The fix: the poster now ignores spaces when it compares names. Lesson: when a system matches by name, small spelling differences silently break the link, so check the exact name the other system uses.

## Nov 5, 2026 — An alarm clock that sometimes doesn't ring
Our auto-poster runs on GitHub's free timer ("cron"), set for every 30 minutes. Today GitHub skipped most of those runs: free timers set for :00 and :30 wait behind everyone else's, and GitHub drops them when it is busy. That is why nothing went out last night or this morning. Fix: the timer now fires at :07 and :37, quieter minutes. For a big night we also press the button by hand. Lesson: a free schedule is best-effort, so anything time-critical gets a manual push and a receipt that proves it happened.

## Nov 6, 2026 — A video is a recipe, not a camera
Our Reels are not filmed; they are cooked. A small tool (tools/reels/make_reel.py) takes a recipe: the story card plus four or five "beats" (one screen of big text and a caption each). ffmpeg, a free video tool, turns each beat into a five-second shot, slides the text in, and stitches the shots together. Because it's a recipe, any desk can make a Reel in a minute with no camera and no license risk. Today's first try broke on one missing pair of quote marks in the instructions to ffmpeg: computers read a comma as "next instruction" unless it's wrapped in quotes.

## Nov 6, 2026 — Taking the photo from somewhere else
Our Claude workroom has a locked front door to the internet: it can reach GitHub but not Facebook, Variety or even our own live sites. Instead of stopping, we hand the camera to GitHub's own computers, which can reach everything. The new "Receipts camera" (Actions tab) opens each live page and post, takes a screenshot, asks Meta to confirm each post exists, and files the proof in runbook/receipts/. Lesson: when one door is locked, find the worker who already has a key, and make the proof automatic so nobody has to take it by hand.

## Nov 10, 2026 — Check the picture before it goes out
Our first SKVLK Fest stories used photos of the venue taken before guests arrived: empty sofas and lounge furniture. They were real and licensed, but they told the wrong story; a news photo has to show the event itself. Fix: every story and post now uses event-night photos (crowd, stage, performers), and the desks have a rule: before publishing, ask "does this picture show the moment the headline is about?" Empty rooms, setups and furniture never lead a story.

## Nov 11, 2026 — Fix the mold, not the cookie
Most of our pages are baked by a program (wire.py, render_site.py, build.py) from a template, the way cookies come from a mold. If you only decorate the cookies, the next batch comes out plain: the hourly rebuild would have erased the new social-icon band. So the band went into the mold (each site's footer template) and onto the hand-made pages once. Lesson: when a change must last on every page, put it where the pages are made, not on the pages.

## Nov 11, 2026 — A real photo, the legal way, in the right shape
Terry wanted real photographs instead of text cards. The free, legal source is Wikimedia Commons: photographers there let anyone reuse their pictures if we credit them and name the license (like CC BY, "credit the author"). Every story now names the photographer, the license and the Commons link. Two snags taught two lessons. First, Wikimedia slows down anyone who asks too fast, so we fetch its ready-made smaller copies (thumbnails) instead of giant originals. Second, Instagram only accepts photos between 4:5 (tall) and 1.91:1 (wide); a 2:3 portrait would be refused, so tall photos are trimmed to 4:5 before publishing.

## Nov 19, 2026 — Check the source before you say "confirmed"
Fan sites and ticket aggregators are like gossip: often right, sometimes stale. Search results showed Freda Payne with "no upcoming shows" on some sites and a Jan. 8 date on another. We only called it confirmed once the arena's own page and Ticketmaster, the people actually selling the seats, said the same thing. Lesson: for dates, the official source is whoever owns the room or sells the ticket; everything else is a lead, not a fact.

## Nov 19, 2026 — Say who saw it
Gospel News Access wanted to say Tevin Campbell thanked God for his birthday. We searched and found no interview where he says that, so we could not print it as his quote. What we do have is a witness: Terry was in the room. So every faith line names its source ("according to Gospel News Access publisher Terry Bryant, who attended"). That is called attribution: telling readers who saw or said a thing. Without it, an eyewitness memory reads like a quote we made up, and one complaint from his team could cost us the access we just earned. Lesson: if you saw it, say you saw it; never put words in someone's mouth.

## Nov 21, 2026 — A "flag" keeps a story off the front-page lead
The homepage puts the newest story on top automatically. King Larry is a news item, not a feature, so its entry in data/originated.json carries `"no_lede": true`. Think of it as a sticky note that says "not for the window display." wire.py reads the note and slots the story after the top three, so the current lead stays put. Without it, the newest story would have bumped the lead.

## Nov 21, 2026 — Google doesn't come when you ring the bell
Big outlets show up in Google within minutes not because they ping Google, but because Google already trusts them and checks their sites almost constantly. That trust is earned: being the source others cite, owning a beat, clean fast pages, honest timestamps and named reporters. Bing has a doorbell (IndexNow, which we use); Google doesn't. Lesson: speed comes from trust, and trust comes from being first and original on our beats. Full playbook: reports/Top of Google News playbook.md.

## Nov 22, 2026 — One light switch for ads
Google ads need a small line of code in the top section of every page (the "head", the part readers never see), plus a file called ads.txt that proves to advertisers we really sell space through Google. Instead of pasting that line into 50 pages by hand, there is one switch: ADSENSE_PUB at the top of wire.py. Fill it in and run tools/adsense.py, and every page gets the line between two marker comments; empty it and run again, and every line comes back out. The markers are like labels on a fuse box: the tool always knows exactly which wire is its own, so it never touches anything else. It also leaves press releases ad-free, because a client paid for that page.

## Nov 28, 2026 — Write it once, sell it many times
Every playbook we write for ourselves is a product waiting to be packaged, like a chef's recipe that can become a cookbook. We keep the private master (with real contacts) in Drive and sell a "teaching edition" that shows the method without giving away the phone numbers. Without that split, selling the guide would mean selling your Rolodex. The list of sellable work lives in the IP VAULT doc.

## Nov 28, 2026 — A pattern is a forecast, not a fact
Most big events repeat on a rule, like a birthday that always falls on "the second Sunday of January." Knowing the rule lets us pencil in 2027 dates a year early. That is an "estimated" date. It only becomes "confirmed" when the organiser announces it. The master calendar marks every row one way or the other, because a guess that looks like a fact is how you book a flight to a festival that moved. This year, three "regular" events (Joy Awards, NATPE and VidCon Anaheim) were cancelled or moved, which is exactly why we check.

## Nov 30, 2026 — The close is where PR gets paid
A big event is like a restaurant dinner: the cooking is the event, the crisis save is the rescue, but the bill comes at the end. If nobody brings the check (thank-yous, recaps, a wrap report, an invoice), the guests leave happy and you get nothing. Top firms run a fixed close-out at 24 hours, 7 days and 30 days. We now do too: runbook/pr-event-protocol.md.

## Dec 3, 2026 — A timer is a request, not a promise
We told GitHub "rebuild the site every hour." GitHub treats that like a bus timetable on a busy road: at the top of the hour everyone's job is waiting, so it quietly skips some runs. Ours ran about once a day, which is why the front page looked like yesterday's paper. Moving the run to 17 minutes past the hour (off the rush) gets more of them through. Lesson: when something is "scheduled," check the log to see that it actually ran.

## Dec 3, 2026 — A checklist is a smoke test
Before a show, a producer walks the stage and taps every mic. Engineers call that a "smoke test": a fast pass that touches every part once to see if anything is obviously broken. runbook/check-everything.html is Terry's smoke test for every site, page and account. Without it, a broken page only gets found when a reader or client finds it first.

## Dec 3, 2026 — A refresh token is a valet key
When you hand a valet your car, you give them a valet key. It starts the car but can't open the trunk, and you can take it back. A "refresh token" works the same way for YouTube. Terry signs in once, and Google gives the agent a key that can only upload videos. The agent never learns Terry's password, and she can cancel the key anytime in her Google account. That's why the key lives in GitHub Secrets (a locked glovebox) and never in a file.
