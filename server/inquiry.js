/**
 * Projektanfragen von der öffentlichen Website (/anfrage/).
 * Serverseitige Validierung, Honeypot, Mindest-Ausfüllzeit, Rate-Limit
 * (pro Instanz im Speicher und über die Datenbank, damit es auch serverless
 * greift). Die Anfrage wird gespeichert und intern per E-Mail gemeldet.
 * Der Absender erhält keine automatische E-Mail (kein Missbrauch als Spam-Relay).
 */
const crypto = require('node:crypto');
const express = require('express');
const rateLimit = require('express-rate-limit');
const db = require('./db');
const { sendMail } = require('./mailer');

const router = express.Router();
const INQUIRY_TO = process.env.INQUIRY_TO || 'support@vertriebsportal.ch';
const HASH_SALT = process.env.SESSION_SECRET || 'vp-inquiry';
const ZIELE = { website: 'Neue Website', leads: 'Mehr Anfragen / Leads', marketing: 'Marketing & Werbung', vertrieb: 'Vertrieb digitalisieren' };
const MAX_PER_HOUR = 5;

const limiter = rateLimit({
  windowMs: 60 * 60 * 1000,
  limit: MAX_PER_HOUR,
  standardHeaders: 'draft-7',
  legacyHeaders: false,
  message: { error: 'Zu viele Anfragen in kurzer Zeit. Bitte versuche es später erneut.' },
});

const clean = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F\u007F]/g, '').trim().slice(0, max);
const oneLine = (v, max) => clean(v, max).replace(/[\r\n]+/g, ' ');
const EMAIL_RE = /^[^\s@<>()]+@[^\s@<>()]+\.[^\s@<>()]{2,}$/;
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

function validate(body) {
  const b = body && typeof body === 'object' ? body : {};
  const data = {
    firma: oneLine(b.firma, 120),
    name: oneLine(b.name, 120),
    email: oneLine(b.email, 160).toLowerCase(),
    telefon: oneLine(b.telefon, 40),
    branche: oneLine(b.branche, 80),
    interesse: oneLine(b.interesse, 120),
    ziel: (Array.isArray(b.ziel) ? b.ziel : b.ziel ? [b.ziel] : []).map(String).filter((z) => ZIELE[z]).slice(0, 4),
    budget: oneLine(b.budget, 40),
    beschreibung: clean(b.beschreibung, 3000),
    quelle: oneLine(b.quelle, 20),
  };
  const errors = {};
  if (!data.firma) errors.firma = 'Bitte gib dein Unternehmen an.';
  if (!data.name) errors.name = 'Bitte gib deinen Namen an.';
  if (!EMAIL_RE.test(data.email)) errors.email = 'Bitte gib eine gültige E-Mail-Adresse an.';
  if (data.telefon && !/^[+\d][\d\s/().-]{5,}$/.test(data.telefon)) errors.telefon = 'Bitte prüfe die Telefonnummer.';
  return { data, errors };
}

let schemaReady = null;
function ensureTable() {
  if (!schemaReady) {
    schemaReady = db.query(`
      CREATE TABLE IF NOT EXISTS inquiries (
        id SERIAL PRIMARY KEY,
        company TEXT NOT NULL,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        phone TEXT NOT NULL DEFAULT '',
        branche TEXT NOT NULL DEFAULT '',
        interest TEXT NOT NULL DEFAULT '',
        goals TEXT NOT NULL DEFAULT '',
        budget TEXT NOT NULL DEFAULT '',
        message TEXT NOT NULL DEFAULT '',
        source TEXT NOT NULL DEFAULT '',
        ip_hash TEXT NOT NULL DEFAULT '',
        email_sent BOOLEAN NOT NULL DEFAULT false,
        created_at TIMESTAMPTZ NOT NULL DEFAULT now()
      );
      CREATE INDEX IF NOT EXISTS idx_inquiries_ip_created ON inquiries(ip_hash, created_at);
    `).catch((err) => { schemaReady = null; throw err; });
  }
  return schemaReady;
}

router.post('/', limiter, async (req, res) => {
  const body = req.body || {};
  // Honeypot oder zu schnell ausgefüllt: still "ok" antworten, nichts speichern.
  if (clean(body.website, 200) || (Number(body.elapsed) > 0 && Number(body.elapsed) < 2500)) {
    return res.status(200).json({ ok: true });
  }
  const { data, errors } = validate(body);
  if (Object.keys(errors).length) {
    return res.status(400).json({ error: Object.values(errors)[0], fields: errors });
  }
  const ipHash = crypto.createHash('sha256').update(HASH_SALT + '|' + (req.ip || '')).digest('hex').slice(0, 32);

  let id = null;
  try {
    await ensureTable();
    const recent = await db.query(
      "SELECT count(*)::int AS n FROM inquiries WHERE ip_hash = $1 AND created_at > now() - interval '1 hour'", [ipHash]);
    if (recent.rows[0].n >= MAX_PER_HOUR) {
      return res.status(429).json({ error: 'Zu viele Anfragen in kurzer Zeit. Bitte versuche es später erneut.' });
    }
    // Datensparsamkeit: IP-Kurzwerte älter als 30 Tage entfernen.
    db.query("UPDATE inquiries SET ip_hash = '' WHERE ip_hash <> '' AND created_at < now() - interval '30 days'").catch(() => {});
    const r = await db.query(
      `INSERT INTO inquiries (company, name, email, phone, branche, interest, goals, budget, message, source, ip_hash)
       VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11) RETURNING id`,
      [data.firma, data.name, data.email, data.telefon, data.branche, data.interesse,
        data.ziel.map((z) => ZIELE[z]).join(', '), data.budget, data.beschreibung, data.quelle, ipHash]);
    id = r.rows[0].id;
  } catch (err) {
    console.error('[inquiry] Speichern fehlgeschlagen:', err.message);
  }

  const lines = [
    ['Unternehmen', data.firma], ['Name', data.name], ['E-Mail', data.email], ['Telefon', data.telefon],
    ['Branche', data.branche], ['Interesse', data.interesse], ['Ziel', data.ziel.map((z) => ZIELE[z]).join(', ')],
    ['Budgetrahmen', data.budget], ['Beschreibung', data.beschreibung],
  ].filter(([, v]) => v);
  let mailed = false;
  try {
    await sendMail({
      to: INQUIRY_TO,
      replyTo: data.email,
      subject: `Neue Projektanfrage${id ? ' #' + id : ''}: ${data.firma}`,
      text: lines.map(([k, v]) => `${k}: ${v}`).join('\n'),
      html: '<h2>Neue Projektanfrage</h2><table cellpadding="4">' +
        lines.map(([k, v]) => `<tr><td valign="top"><b>${esc(k)}</b></td><td>${esc(v).replace(/\n/g, '<br>')}</td></tr>`).join('') + '</table>',
    });
    mailed = true;
    if (id) db.query('UPDATE inquiries SET email_sent = true WHERE id = $1', [id]).catch(() => {});
  } catch (err) {
    console.error('[inquiry] E-Mail fehlgeschlagen:', err.message);
  }

  if (!id && !mailed) {
    return res.status(503).json({ error: 'Die Anfrage konnte gerade nicht übermittelt werden.' });
  }
  return res.status(201).json({ ok: true });
});

module.exports = router;
module.exports.validate = validate;
