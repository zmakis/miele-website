# Miele Satellite Antenna website

Source for https://www.mielesatelliteantenna.com

## Layout

- `public/` – the live website. Everything in here is copied to `public_html` on the server.
- `build/` – the page generator. `build.py` writes `index.html`, `services.html`,
  `areas/*.html`, `privacy-policy.html`, `404.html`, `sitemap.xml` and
  `js/channels-data.js` into `public/`. `data.py` holds the towns, TV stations,
  services and FAQ.
- `.cpanel.yml` – deploy steps used by cPanel's Git Version Control.
- `deploy.sh` – the same deploy, run automatically by a cron job.

## Making a change

1. Edit `build/data.py` / `build/build.py` (or the hand-written files in
   `public/`: `css/site.css`, `js/site.js`, `contact.php`, `.htaccess`).
2. Run `python3 build/build.py`.
3. Commit and push to `main`. The server picks it up within 10 minutes.

## Photos and reviews

- Gallery: replace `public/images/gallery/job-1.jpg` … `job-6.jpg` (same names).
- Reviews: in `build/build.py`, search for `REVIEWS:`. Only real customers' words.

## Never delete on the server

`.well-known/`, `assets/`, `cgi-bin/`, `google83d81aff232e5238.html`,
`C0A7EA9A267D0F50748EDD3790B09D44.txt` – they are not in this repository and
the deploy never removes files.
