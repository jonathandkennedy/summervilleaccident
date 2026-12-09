# SEMDash Findings and Actions, December 9, 2026

This report turns the December 8 SEMDash pull into actions. The pull is in the Google Drive folder "Frost Law Group SEMDash Data December 2026". Every SEMDash number below comes from that folder. Anything I checked myself says where it came from.

## The Short Version

The site does not rank because it has almost no authority yet, not because pages are missing.

- **Pages.** All 24 Summerville seed keywords already map to a matching page (see the table below).
- **Links.** Competitors have 431 to 1,496 referring domains. This site has 96, and only 4 of them are real links (frostlawgroupsc.com, attorneyslisted.com, juridipedia.com and injury-attorney-lawyer.com).
- **Local pack.** The pack holds the Summerville searches. Steinberg and Crantford Meehan appear in it for 11 of the 24 seeds, mdswlegal.com for 8 and Joye for 7.
- **AI Overviews.** Frost Law Group already shows inside the Overviews for the motorcycle and dog bite searches. That listing comes from the Google Business Profile, not the website.

The biggest wins are off-site: the Google Business Profile, citations, directory listings and real links. The site work this pass is small. It adds a blog RSS feed, because Feedspot is the strongest domain in the backlink gap and it lists law blogs by their feeds.

## Corrections to the SEMDash Summary

**The site is not client-side rendered.** On December 9 I requested the home page, the at-fault answer page and the dog bite parent with plain curl, which runs no JavaScript. Each one returned the full HTML, with its H1, title and body text (85 KB, 50 KB and 86 KB). The site is generated as static HTML, so rendering does not explain the low keyword count. The site's age and authority do.

**The non-www redirect is fine.** `summervilleaccidentattorney.com` answers with a single 308 to `https://www.summervilleaccidentattorney.com/`. A single permanent hop passes link signals, so backlinks to the bare host still count for the www site. `site/verify_live.py` checks this on every release.

**The hands-free fine is already covered.** The gap list includes "sc new $200 driving fine" (3,600 searches). The distracted driving child and the South Carolina car accident laws answer page already state the $100 and $200 fines and the 2 points. No edit is needed.

## Seed Keyword Coverage

Every seed has a page. None of these needs a new page. They need authority and the local pack.

| Seed | Page that targets it |
|---|---|
| summerville personal injury lawyer, personal injury lawyer near me | `/` |
| car accident lawyer summerville sc, summerville car accident attorney | `/car-accident-attorneys-in-summerville/` |
| truck accident lawyer summerville sc | `/truck-accident-attorneys-in-summerville/` |
| motorcycle accident lawyer summerville sc | `/motorcycle-accident-attorneys-in-summerville/` |
| dog bite lawyer summerville sc | `/dog-bite-attorneys-in-summerville/` |
| slip and fall lawyer summerville sc | `/slip-and-fall-attorneys-in-summerville/` |
| wrongful death lawyer summerville sc | `/wrongful-death-attorneys-in-summerville/` |
| uber accident lawyer charleston sc | `/rideshare-accident-attorneys-in-summerville/uber-accident-lawyers-in-summerville/` |
| pedestrian accident lawyer summerville | `/pedestrian-accident-attorneys-in-summerville/` |
| personal injury lawyer dorchester county sc | `/personal-injury-attorneys-in-dorchester-county/` |
| goose creek, ladson, moncks corner car accident lawyer | the three Berkeley County city pages |
| north charleston, mount pleasant, west ashley car accident lawyer | the Charleston County city pages |
| charleston car accident lawyer | `/personal-injury-attorneys-in-charleston-county/car-accident-lawyers-in-charleston-county/` (see decision 1 below) |
| walterboro car accident lawyer | `/personal-injury-attorneys-in-colleton-county/walterboro-car-accident-lawyers/` |
| is south carolina an at fault state | `/car-accident-attorneys-in-summerville/is-south-carolina-an-at-fault-state/` (SEMDash position 25) |
| south carolina statute of limitations car accident | `/car-accident-attorneys-in-summerville/south-carolina-car-accident-statute-of-limitations/` |
| how much is my car accident case worth sc | `/car-accident-attorneys-in-summerville/how-much-is-my-car-accident-case-worth/` |
| abogado de accidentes summerville sc | `/es/abogado-de-accidentes-de-carro-en-summerville/` |

## What Changed on the Site

**Blog RSS feed.** The build now writes `/feed.xml`, an RSS 2.0 feed of all 17 posts.
- Each item carries the post's headline, summary, date, category, byline and cover photo, so the feed adds no copy of its own.
- Every page's head now carries a `rel="alternate"` link to the feed, so feed readers and directories can find it.
- Vercel serves the feed as `application/rss+xml`.

Feedspot (Domain Rank 77) links to all four top competitors from its "Top 80 South Carolina Law RSS Feeds" list, and it lists blogs by their feeds. Submit the feed there once it is live (action 4 below).

## Off-Site Actions, In Priority Order

These need LLG or the firm. Claude cannot do them from the repository.

### 1. Google Business Profile

The profile drives the local pack and the AI Overview listing, so it carries most of the weight for these searches. Check four things in the GBP dashboard.

- **Website link.** On December 8 my own check found the profile linking to frostlawgroupsc.com. The SEMDash AI Overview pull the same day shows it linking to summervilleaccidentattorney.com. If someone has already changed it, this item is closed. If not, point it at the injury site, or add a practitioner profile for each attorney that links to the injury site.
- **Categories.** The primary category should be "Personal injury attorney". Add the matching secondary categories the firm wants to rank for.
- **Rating.** SEMDash saw 4.9 stars from 35 reviews in the AI Overview listing. The site's approved proof point is "rated 4.8 stars on Google" (`RATING` in `site/content/firm.py`). Understating is compliant, so the site needs no change today. If the firm wants 4.9 on the site, it approves the new figure and Claude updates `RATING`.
- **Reviews.** Ask satisfied injury clients for reviews on a steady schedule. Review count and recency feed local pack ranking.

### 2. Fix the Firm's Listings Elsewhere

A web search on December 9 surfaced Avvo profiles for Tara Frost and Jack Frost. The search snippets showed other addresses for the firm: "Po Box 1986, Summerville, SC 29484-1986" and "126 E 2nd N Street". The site and the footer use 128 Linwood Lane.

Mismatched names, addresses and phone numbers weaken local ranking. Claim both Avvo profiles. Set the address to the one on the Google Business Profile, set the phone to (843) 242-0821, and add personal injury practice areas with a link to the injury site.

The same search showed a Super Lawyers profile for Jack Frost that lists criminal defense. Add personal injury and the injury site link if the platform allows it. Do not quote any Super Lawyers rating on the site, because the hard rules bar award language.

### 3. Get Listed Where the Summerville Results Already Are

These directories rank on page one of the 24 Summerville searches. A listing there puts the firm in front of searchers even before the site ranks.

| Directory | Appearances in the 24 Summerville SERPs |
|---|---|
| yelp.com | 6 |
| expertise.com | 5 |
| lawyers.findlaw.com | 4 |
| attorneys.superlawyers.com | 4 |
| lawyers.law.cornell.edu | 4 |
| justia.com | 3 |
| avvo.com | 2 |
| bbb.org, lawinfo.com | 1 each |

Free profiles are available on Justia, FindLaw, Cornell LII, Avvo and BBB.

### 4. The Backlink Gap Domains

SEMDash found five domains that link to all four top competitors and not to us.

- **rss.feedspot.com** (Domain Rank 77, nofollow). Submit `https://www.summervilleaccidentattorney.com/feed.xml` after this release deploys.
- **lantern.llc** (Domain Rank 40, follow). It is a local business directory with North Charleston personal injury listings. Request a listing.
- **motoreps.com** (Domain Rank 19, follow). It lists motorcycle injury lawyers by city. Request a North Charleston or Summerville listing.
- **azlawyermarketing.com** (Domain Rank 21, nofollow). Its South Carolina page lists firms. This one is low value.
- **beforeattorney.com** (Domain Rank 0, follow). List the firm under personal injury, not workers' compensation, because the site carries no workers' compensation content.

### 5. Spam Links and the Disavow File

SEMDash lists 117 referring domains. They break down this way.

- **63 link-selling domains.** Their anchors advertise PBN links, outreach links, a Pinterest tool, or casino and betting sites, and they all point at the bare domain.
- **28 site-info pages.** These are website-worth, URL-shortener and stats pages.
- **4 real links.** frostlawgroupsc.com, attorneyslisted.com, juridipedia.com and injury-attorney-lawyer.com.

Google says it ignores links like these, and most sites never need the disavow tool. So the disavow file is ready but held.

`disavow-2026-12-09.txt` lists the 63 link-selling domains. Open Search Console's Manual Actions report for the site. If it shows "Unnatural links to your site", upload the file. If it shows no issues, leave it alone.

### 6. Real Search Data

SEMDash returned search volume for only 1 of the 24 seeds. Its database misses most low-volume local searches, so it reads 0 keywords for a site that Search Console may show getting impressions. Export the Search Console Performance report (queries and pages, last 3 months) and share it. Claude can then tune titles and links against the queries the site already shows for.

SEMDash has no rank tracker. As a baseline, re-run the 24 Live SERP checks once a month (240 credits) and compare. Do not page through the Keyword Gap. Page one was national "near me" and workers' compensation terms, and the rest would cost about 3,775 credits.

## Decisions for Daylin

### Decision 1. A Charleston Car Accident City Page

"car accident attorneys charleston sc", "car accident attorney charleston sc" and "auto accident lawyer charleston" each show 1,300 monthly searches at Keyword Difficulty 23 to 26. mdswlegal.com ranks 7 to 19 for them with a city page. The site has only the county-level page "Car Accident Lawyers in Charleston County". SEMDash shows the Charleston personal injury city page at position 86 for "charleston car accident attorney". That suggests Google reads these searches as city intent.

- **Option A.** Add `/personal-injury-attorneys-in-charleston-county/charleston-car-accident-lawyers/` as a city child, the same pattern as the Mount Pleasant and West Ashley pages. This changes Manifest v7 and needs approval. The county car page would then need a clear county-wide angle so the two pages do not compete.
- **Option B.** Keep one page and let authority build.

I recommend Option A. It is the largest local commercial keyword set in the data.

**Approved and built December 9, 2026.** Daylin chose Option A. The page covers the city of Charleston itself: city police, campus police and Berkeley County side reports, I-26 and I-526, the James Island Expressway, Folly Road and Maybank Highway, the speed and belt rules, and rental, rideshare and uninsured claims. The county car page keeps its county-wide angle, and the build's cannibalization check passes.

### Decision 2. New Answer Pages

**Approved and built December 9, 2026.** Daylin approved all four outlines below and the pages went ahead without the kit zip. Their sidecars were written in the session and need adding to the kit. The four-way page's H1 and slug became "Who Goes First at a Four-Way Stop in South Carolina", because "right of way at a four-way stop" repeats a word in the SEO title. The wrongful death page names neither of Tara's judgeships.

The gap list and the People Also Ask boxes in the live Summerville SERPs point to four questions the site does not answer on a page of their own. Each would follow the answer page rules: the question is the H1 and the slug, and the first paragraph answers it in 40 to 60 words. Each would sit under its parent and use sources already in the repository where possible. Any new fact goes in the page sidecar, which needs the kit zip.

**1. Who Has the Right of Way at a Four Way Stop in South Carolina**
- **Slug.** `/car-accident-attorneys-in-summerville/who-has-the-right-of-way-at-a-four-way-stop-in-south-carolina/`
- **Demand.** "who goes first at a four way stop" 2,900, "who goes first at a 4 way stop" 2,900, "right of way four way stop" 1,600. mdswlegal.com ranks 17 to 18 with an FAQ page.
- **Outline.**
  - H2: The Four Way Stop Rule Under South Carolina Law
    - H3: Who goes first
    - H3: Two drivers arriving together
    - H3: Left turns
  - H2: How Fault Is Decided After a Four Way Stop Crash in Summerville
    - H3: Witness and camera evidence
    - H3: Comparative negligence
  - H2: Talking to a Summerville Car Accident Lawyer About an Intersection Crash
- **Sources.** S.C. Code § 56-5-2330 (already cited on the site), § 56-5-2320 (already cited), and the SCDMV Driver's Manual (new, so it needs a sidecar entry).

**2. Do You Have to Report a Dog Bite in South Carolina**
- **Slug.** `/dog-bite-attorneys-in-summerville/do-you-have-to-report-a-dog-bite-in-south-carolina/`
- **Demand.** It appeared in the People Also Ask box for "dog bite lawyer summerville sc" as "Do I have to report a minor dog bite?".
- **Outline.**
  - H2: Who Reports a Dog Bite in South Carolina
    - H3: The doctor's duty
    - H3: The quarantine that follows
  - H2: Reporting a Bite in Summerville and Dorchester County
  - H2: Why the Bite Report Matters to a Dog Bite Claim
  - H2: Talking to a Summerville Dog Bite Lawyer After a Bite
- **Sources.** S.C. Code §§ 47-5-90 and 47-5-100 (already cited on the dog bite pages). The county's reporting contact is new and must come from the Dorchester County or DPH site.

**3. What Is the Statute of Limitations for Wrongful Death in South Carolina**
- **Slug.** `/wrongful-death-attorneys-in-summerville/what-is-the-statute-of-limitations-for-wrongful-death-in-south-carolina/`
- **Demand.** It appeared in the People Also Ask box for "wrongful death lawyer summerville sc".
- **Outline.**
  - H2: The Three Year Rule
    - H3: When the clock starts
    - H3: Survival claims on the same clock
  - H2: Shorter Deadlines When a Government Driver or Property Is Involved
  - H2: Talking to a Summerville Wrongful Death Lawyer Before the Deadline
- **Sources.** S.C. Code § 15-3-530(6) and § 15-78-110 (both already cited on the site).
- **Overlap.** The wrongful death parent has a "Three-Year" section. The answer page must stay narrower than that section. Do not mention Tara's probate judgeship anywhere on the page.

**4. What Are South Carolina's Slip and Fall Laws**
- **Slug.** `/slip-and-fall-attorneys-in-summerville/what-are-south-carolinas-slip-and-fall-laws/`
- **Demand.** "slip and fall laws" 12,100 nationally (Steinberg ranks 15). It also appeared in the People Also Ask box as "Is it worth suing for a slip and fall?".
- **Outline.**
  - H2: The Duty a Property Owner Owes You in South Carolina
    - H3: Invitees, licensees and trespassers
  - H2: Proving the Owner Knew About the Hazard
  - H2: Deadlines for a Slip and Fall Claim
  - H2: Talking to a Summerville Slip and Fall Lawyer
- **Sources.** Use the premises liability child's existing sources.
- **Overlap.** It can overlap "Premises Liability Lawyers in Summerville", so the build's cannibalization check must pass.

Lower priority is "What Are South Carolina's Car Seat Laws" (2,900 searches, mdswlegal.com ranks 20). Its searchers are mostly parents checking the rules, not injured people.

### Not Worth Pursuing

- **National "near me" and generic terms.** Examples are "car accident attorney near me" (74,000) and "attorney vs lawyer". Statewide firms rank for these with their statewide domains. A one-office firm wins "near me" searches through the local pack, which is action 1.
- **Workers' compensation terms.** They are out of scope by rule.
- **Fee questions.** Examples are "How much should a car accident lawyer charge?" and "attorney fees for car accident". Page copy carries no fee language by rule.
