# YouTube Daily Brief Desk

**What it does:** every day at 8:23 AM Pacific, for each brand, it turns the site's newest stories (last 48 hours, our reporting and our photos only) into one vertical "Daily Brief" Short of about 30 seconds, then uploads it to that brand's channel. If there are no new stories, there's no video. Receipts go in `data/youtube-posted.json`.

**Files:** `scripts/youtube_brief.py` (the desk) · `tools/reels/make_reel.py` (the video maker) · `.github/workflows/youtube.yml` (the timer)

**How to trigger it by hand:** go to Actions → YouTube Daily Brief → Run workflow. Tick "dry run" to make the videos without uploading them. The videos appear under the run as the download "daily-briefs".

**Cost:** $0. The YouTube Data API is free, and its daily quota covers 5 uploads.

## Status per brand
| Brand | YouTube channel | Secret |
|---|---|---|
| Newswire Hollywood | youtube.com/@newswirehollywood | YT_TOKEN_NWH: not yet |
| Hollywood News Access | none yet | YT_TOKEN_HNA |
| Gospel News Access | none yet | YT_TOKEN_GNA |
| World Newswire Press | none yet | YT_TOKEN_WNP |
| PR STARPOWER | none yet | YT_TOKEN_PRS |

## One-time setup (Terry signs in; the desk guides every click)
1. Create a free Google Cloud project: https://console.cloud.google.com/projectcreate (name: Newswire YouTube Desk).
2. Turn on the YouTube Data API v3: https://console.cloud.google.com/apis/library/youtube.googleapis.com
3. Set up the consent screen ("Google Auth Platform"), audience External, then **Publish app → In production**. If you skip this step, Google kills the key every 7 days.
4. Create an OAuth client of type **Web application**, with redirect URI `https://developers.google.com/oauthplayground`. Its ID and secret go into GitHub Secrets as YT_CLIENT_ID and YT_CLIENT_SECRET. They never go in a file or in chat.
5. For each channel: open https://developers.google.com/oauthplayground. Under the gear icon, choose "Use your own OAuth credentials". Authorize the scope `https://www.googleapis.com/auth/youtube.upload`, sign in, and **pick that brand's channel**. Then click "Exchange authorization code for tokens". The refresh token goes into GitHub Secrets as YT_TOKEN_<BRAND>.
6. Apply for the free API audit: https://support.google.com/youtube/contact/yt_api_form. **Until Google approves it, every video the API uploads stays Private.** The desk logs "private". After approval, uploads go public.

Secrets page: https://github.com/newswirehollywood-eng/newswire/settings/secrets/actions
