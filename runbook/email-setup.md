# ONE INBOX FOR EVERY BRAND — Google Workspace setup (Nov 30, 2026)

Main account: info@prstarpower.com (Google Workspace Business Starter, 1 user, trial ends ~Dec 11).
Cost: one user, about $7/month on the yearly plan. Extra domains are FREE. Google allows far more domains than we will ever use, and up to 30 extra addresses (aliases) per user.

Domains going into this one inbox (as "secondary domains"):
| Domain | Addresses (aliases on info@prstarpower.com) | Old mail at GoDaddy? |
|---|---|---|
| prstarpower.com | info@ (main) | YES: import before cancelling GoDaddy email |
| newswirehollywood.com | info@, news@, calendar@, wire@, advertising@, corrections@, tips@ | YES (info@ on Microsoft 365): import first |
| worldnewswirepress.com | info@, advertising@ | no (GoDaddy authorized Nov 30) |
| hollywoodnewsaccess.com | info@, advertising@ | check |
| gospelnewsaccess.com | info@, advertising@ | check |
| htaassociates.com | info@ | YES (own email): import first, do last |
| djmatari.com (owned, Nov 30) | info@, booking@ | check |
Total aliases: about 20 of 30 allowed.

HTA note: Terry chose to keep HTA in the same inbox (Nov 30). A Gmail label keeps it apart. If HTA ever needs its own staff or confidentiality, add a second user (+$7/month).

## Per domain, 4 steps (repeat for each)
1. Add it: https://admin.google.com/ac/domains/manage > Add a domain > type it > Secondary domain > Add domain and start verification. If Google offers "Sign in to GoDaddy", use it: it adds the records automatically.
2. Verify (manual way): Google shows a TXT code. GoDaddy: https://dcc.godaddy.com/domains > the domain > DNS > Add New Record > Type TXT, Name @, Value = the code > Save. Back in Google: Verify.
3. Switch mail to Google (only after old mail is imported, for domains with GoDaddy mail): in GoDaddy DNS, delete the old MX records, add MX, Name @, Value smtp.google.com, Priority 1. Edit the TXT record that starts v=spf1 so it reads exactly: v=spf1 include:_spf.google.com ~all (only one v=spf1 record allowed). Never touch the A records or the www CNAME: those keep the website up.
4. DKIM (anti-spam stamp): https://admin.google.com/ac/apps/gmail/authenticateemail > pick the domain > Generate new record > add it at GoDaddy as TXT, Name google._domainkey > back in Google: Start authentication.

## Once, after the domains are in
- Add the addresses: https://admin.google.com/ac/users > click Terry (info@prstarpower.com) > User information > Alternate emails (email aliases) > add each address in the table.
- Reply as each brand: https://mail.google.com/mail/u/0/#settings/accounts > Send mail as > Add another email address (leave "Treat as an alias" ticked).
- Sender name: same page > Send mail as > edit info@prstarpower.com > Name: PR STARPOWER.
- Old mail import: https://admin.google.com/ac/migrate (Data migration > Microsoft Office 365). If GoDaddy blocks it, the desk gives plan B.
- Pick the yearly plan by Dec 11: https://admin.google.com/ac/billing
- Cancel GoDaddy email ONLY after every import is done.
