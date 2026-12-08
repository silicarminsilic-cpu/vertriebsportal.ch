const express = require('express');
const db = require('./db');
const { lookupProduct, budgetBasePrice, PACKAGE_BRANCHEN } = require('./catalog');
const { buildOfferPdf, buildInvoicePdf } = require('./pdf');
const { sendMail, smtpConfigured } = require('./mailer');
const { requireAuth } = require('./auth');

const router = express.Router();
router.use(requireAuth);

const MAX_ITEMS_PER_ORDER = 30;
const FIRST_ORDER_DISCOUNT_PERCENT = 20;
const TERMS_VERSION = '2026-11';

function resolveItem(raw) {
  const category = String(raw.category || '');

  if (category === 'individuell') {
    const { typkunde: tk, branche: br, ziel, anzahl, zeitraum, zusatz, firma, website, region, budget, briefing } = raw;
    if (!tk || !br || !ziel || !anzahl || !zeitraum || !firma || !region || !budget || !briefing) {
      return { error: 'Bitte alle Pflichtfelder des Auftrags-Wizards ausfüllen.' };
    }
    const unitPrice = budgetBasePrice(String(budget));
    const title = `${br} Kampagne – ${tk}`;
    const description = [
      `Kampagnenziel: ${ziel}`,
      `Umfang: ${anzahl}`,
      `Zeitraum: ${zeitraum}`,
      Array.isArray(zusatz) && zusatz.length ? `Zusatzleistungen: ${zusatz.join(', ')}` : null,
      `Unternehmen: ${firma}`,
      website ? `Website: ${website}` : null,
      `Zielregion: ${region}`,
      `Budget: ${budget}`,
      `Briefing: ${String(briefing).slice(0, 600)}`,
    ].filter(Boolean).join('\n');
    return {
      category, productId: null, title, description,
      quantity: 1, unitPrice, total: unitPrice,
    };
  }

  const productId = String(raw.productId || '');
  const product = lookupProduct(category, productId);
  if (!product) return { error: `Unbekannte Dienstleistung: ${category}/${productId}` };

  const quantity = Math.max(1, parseInt(raw.quantity, 10) || 1);
  if (product.minQty && quantity < product.minQty) {
    return { error: `${product.name}: Mindestbestellmenge ${product.minQty}` };
  }
  let description = `${product.categoryLabel} · ${product.unit}`;
  if (category === 'paket') {
    const variant = String(raw.variant || '');
    if (!PACKAGE_BRANCHEN.includes(variant)) return { error: 'Bitte wähle die Branche für dein Paket.' };
    description = `Paket · Branche: ${variant} · Enthält: ${product.includes}`;
  }
  const total = Math.round(product.price * quantity * 100) / 100;
  return {
    category, productId, title: product.name,
    description,
    quantity, unitPrice: product.price, total, noDiscount: product.noDiscount === true,
  };
}

function summarizeTitle(items) {
  if (items.length === 1) return items[0].title;
  return `Bestellung mit ${items.length} Positionen`;
}

function docNumber(prefix, id, date) {
  return `${prefix}-${date.getFullYear()}-${String(id).padStart(5, '0')}`;
}

function escapeHtml(str) {
  return String(str).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function resolveBilling(raw) {
  const b = raw && typeof raw === 'object' ? raw : {};
  const street = String(b.street || '').trim();
  const zip = String(b.zip || '').trim();
  const city = String(b.city || '').trim();
  const country = String(b.country || '').trim() || 'Schweiz';
  const phone = String(b.phone || '').trim();
  if (!street || !zip || !city || !phone) {
    return { error: 'Bitte Adresse (Strasse, PLZ, Ort) und Handynummer für die Rechnung angeben.' };
  }
  return { street, zip, city, country, phone };
}

// Baut das Adress-/Kontaktobjekt für die PDF-Erzeugung: Name/Firma/E-Mail vom
// Nutzerkonto, Adresse/Telefon als Schnappschuss vom Bestellzeitpunkt (Order),
// damit spätere Adressänderungen alte Rechnungen nicht verändern.
function buildCustomer(user, order) {
  return {
    name: user.name,
    company: user.company,
    email: user.email,
    street: order.billing_street,
    zip: order.billing_zip,
    city: order.billing_city,
    country: order.billing_country,
    phone: order.billing_phone,
  };
}

async function loadOrderWithItems(orderId, userId) {
  const orderRes = await db.query('SELECT * FROM orders WHERE id = $1 AND user_id = $2', [orderId, userId]);
  const order = orderRes.rows[0];
  if (!order) return null;
  const itemsRes = await db.query('SELECT * FROM order_items WHERE order_id = $1 ORDER BY id', [orderId]);
  return { ...order, items: itemsRes.rows };
}

function publicOrder(order) {
  return {
    id: order.id,
    title: summarizeTitle(order.items),
    items: order.items.map((it) => ({
      category: it.category,
      productId: it.product_id,
      title: it.title,
      description: it.description,
      quantity: it.quantity,
      unitPrice: Number(it.unit_price),
      total: Number(it.total),
    })),
    subtotal: Number(order.subtotal),
    listSubtotal: Math.round((Number(order.subtotal) + Number(order.discount_amount)) * 100) / 100,
    discountPercent: order.discount_percent,
    discountAmount: Number(order.discount_amount),
    currency: order.currency,
    offerNumber: order.offer_number,
    invoiceNumber: order.invoice_number,
    status: order.status,
    emailSent: Boolean(order.email_sent),
    createdAt: order.created_at,
  };
}

router.get('/', async (req, res, next) => {
  try {
    const ordersRes = await db.query('SELECT * FROM orders WHERE user_id = $1 ORDER BY id DESC', [req.user.id]);
    const orders = [];
    for (const o of ordersRes.rows) {
      const itemsRes = await db.query('SELECT * FROM order_items WHERE order_id = $1 ORDER BY id', [o.id]);
      orders.push(publicOrder({ ...o, items: itemsRes.rows }));
    }
    res.json({ orders });
  } catch (err) { next(err); }
});

router.post('/', async (req, res, next) => {
  try {
    const rawItems = Array.isArray(req.body.items) ? req.body.items : null;
    if (!rawItems || !rawItems.length) {
      return res.status(400).json({ error: 'Der Warenkorb ist leer.' });
    }
    if (rawItems.length > MAX_ITEMS_PER_ORDER) {
      return res.status(400).json({ error: `Maximal ${MAX_ITEMS_PER_ORDER} Positionen pro Bestellung.` });
    }

    const items = [];
    for (const raw of rawItems) {
      const resolved = resolveItem(raw);
      if (resolved.error) return res.status(400).json({ error: resolved.error });
      items.push(resolved);
    }

    const billing = resolveBilling(req.body.billing);
    if (billing.error) return res.status(400).json({ error: billing.error });

    if (req.body.acceptTerms !== true) {
      return res.status(400).json({ error: 'Bitte bestätige die Rechtlichen Hinweise und die Datenschutzerklärung.' });
    }

    const listSubtotal = Math.round(items.reduce((s, it) => s + it.total, 0) * 100) / 100;

    const { rows: countRows } = await db.query('SELECT COUNT(*)::int AS n FROM orders WHERE user_id = $1', [req.user.id]);
    const isFirstOrder = countRows[0].n === 0;
    const discountPercent = isFirstOrder ? FIRST_ORDER_DISCOUNT_PERCENT : 0;
    // Aktionsprodukte (noDiscount) sind vom Neukundenrabatt ausgenommen.
    const discountable = items.filter((it) => !it.noDiscount).reduce((s, it) => s + it.total, 0);
    const discountAmount = Math.round(discountable * (discountPercent / 100) * 100) / 100;
    const subtotal = Math.round((listSubtotal - discountAmount) * 100) / 100;

    // Rechnungsadresse fürs nächste Mal im Profil vormerken.
    await db.query(
      'UPDATE users SET street = $1, zip = $2, city = $3, country = $4, phone = $5 WHERE id = $6',
      [billing.street, billing.zip, billing.city, billing.country, billing.phone, req.user.id]
    );

    const orderInsert = await db.query(
      `INSERT INTO orders (user_id, status, subtotal, discount_percent, discount_amount, currency, billing_street, billing_zip, billing_city, billing_country, billing_phone, terms_accepted_at, terms_version)
       VALUES ($1, 'Bestellung eingegangen', $2, $3, $4, 'CHF', $5, $6, $7, $8, $9, now(), $10) RETURNING *`,
      [req.user.id, subtotal, discountPercent, discountAmount, billing.street, billing.zip, billing.city, billing.country, billing.phone, TERMS_VERSION]
    );
    const orderRow = orderInsert.rows[0];

    for (const it of items) {
      await db.query(
        `INSERT INTO order_items (order_id, category, product_id, title, description, quantity, unit_price, total)
         VALUES ($1, $2, $3, $4, $5, $6, $7, $8)`,
        [orderRow.id, it.category, it.productId, it.title, it.description, it.quantity, it.unitPrice, it.total]
      );
    }

    const created = new Date(orderRow.created_at);
    const offerNumber = docNumber('AN', orderRow.id, created);
    const invoiceNumber = docNumber('RE', orderRow.id, created);
    await db.query('UPDATE orders SET offer_number = $1, invoice_number = $2 WHERE id = $3', [offerNumber, invoiceNumber, orderRow.id]);

    let order = await loadOrderWithItems(orderRow.id, req.user.id);

    let emailSent = false;
    const customer = buildCustomer(req.user, order);
    try {
      const [offerPdf, invoicePdf] = await Promise.all([
        buildOfferPdf(order, customer),
        buildInvoicePdf(order, customer),
      ]);

      const itemLines = order.items.map((it) => `- ${it.title} (${it.quantity}x): CHF ${Number(it.total).toFixed(2)}`).join('\n');
      const itemLinesHtml = order.items.map((it) => `<li>${escapeHtml(it.title)} (${it.quantity}x): CHF ${Number(it.total).toFixed(2)}</li>`).join('');
      const discountLine = discountAmount > 0
        ? `Inkl. ${discountPercent}% Neukundenrabatt (−CHF ${discountAmount.toFixed(2)}) auf deine erste Bestellung.\n`
        : '';
      const discountLineHtml = discountAmount > 0
        ? `<p>🎉 Inkl. ${discountPercent}% Neukundenrabatt (−CHF ${discountAmount.toFixed(2)}) auf deine erste Bestellung.</p>`
        : '';

      await sendMail({
        to: req.user.email,
        subject: `Deine Offerte & Rechnung – ${offerNumber} / ${invoiceNumber}`,
        text:
          `Hallo ${req.user.name}\n\nVielen Dank für deine Bestellung über vertriebsportal.ch:\n${itemLines}\n\n` +
          discountLine +
          `Im Anhang findest du die Offerte (${offerNumber}) sowie die Rechnung (${invoiceNumber}) über CHF ${Number(order.subtotal).toFixed(2)} zzgl. MWST.\n` +
          `Den Stand deiner Aufträge siehst du jederzeit im Portal unter "Meine Aufträge". Wir melden uns für die nächsten Schritte bei dir.\n` +
          `Es gelten unsere Rechtlichen Hinweise: https://vertriebsportal.ch/#rechtliches\n\n` +
          `Freundliche Grüsse\nvertriebsportal.ch`,
        html:
          `<p>Hallo ${escapeHtml(req.user.name)}</p>` +
          `<p>Vielen Dank für deine Bestellung über vertriebsportal.ch:</p><ul>${itemLinesHtml}</ul>` +
          discountLineHtml +
          `<p>Im Anhang findest du die Offerte (${offerNumber}) sowie die Rechnung (${invoiceNumber}) über CHF ${Number(order.subtotal).toFixed(2)} zzgl. MWST.</p>` +
          `<p>Den Stand deiner Aufträge siehst du jederzeit im Portal unter "Meine Aufträge". Wir melden uns für die nächsten Schritte bei dir.</p>` +
          `<p>Es gelten unsere <a href="https://vertriebsportal.ch/#rechtliches">Rechtlichen Hinweise</a>.</p>` +
          `<p>Freundliche Grüsse<br>vertriebsportal.ch</p>`,
        attachments: [
          { filename: `Offerte-${offerNumber}.pdf`, content: offerPdf, contentType: 'application/pdf' },
          { filename: `Rechnung-${invoiceNumber}.pdf`, content: invoicePdf, contentType: 'application/pdf' },
        ],
      });
      emailSent = true;

      if (process.env.COMPANY_NOTIFY_EMAIL) {
        try {
          await sendMail({
            to: process.env.COMPANY_NOTIFY_EMAIL,
            subject: `Neue Bestellung – ${offerNumber} / ${invoiceNumber}`,
            text:
              `Neue Bestellung über vertriebsportal.ch:\n\n` +
              `Kunde: ${req.user.name} (${req.user.company})\nE-Mail: ${req.user.email}\n\n` +
              `Positionen:\n${itemLines}\n\n` +
              (discountAmount > 0 ? `Neukundenrabatt (${discountPercent}%): −CHF ${discountAmount.toFixed(2)}\n` : '') +
              `Total: CHF ${Number(order.subtotal).toFixed(2)} zzgl. MWST`,
            html:
              `<p>Neue Bestellung über vertriebsportal.ch:</p>` +
              `<p>Kunde: ${escapeHtml(req.user.name)} (${escapeHtml(req.user.company)})<br>E-Mail: ${escapeHtml(req.user.email)}</p>` +
              `<p>Positionen:</p><ul>${itemLinesHtml}</ul>` +
              (discountAmount > 0 ? `<p>Neukundenrabatt (${discountPercent}%): −CHF ${discountAmount.toFixed(2)}</p>` : '') +
              `<p>Total: CHF ${Number(order.subtotal).toFixed(2)} zzgl. MWST</p>`,
          });
        } catch (err) {
          console.error('[orders] Interne Bestell-Benachrichtigung fehlgeschlagen:', err.message);
        }
      }
    } catch (err) {
      console.error('[orders] E-Mail-Versand fehlgeschlagen:', err.message);
    }

    await db.query('UPDATE orders SET email_sent = $1 WHERE id = $2', [emailSent, orderRow.id]);
    order = await loadOrderWithItems(orderRow.id, req.user.id);

    res.status(201).json({ order: publicOrder(order), emailSent, mailSimulated: !smtpConfigured });
  } catch (err) { next(err); }
});

router.get('/:id/offer.pdf', async (req, res, next) => {
  try {
    const order = await loadOrderWithItems(req.params.id, req.user.id);
    if (!order) return res.status(404).json({ error: 'Beleg nicht gefunden.' });
    const pdf = await buildOfferPdf(order, buildCustomer(req.user, order));
    res.setHeader('Content-Type', 'application/pdf');
    res.setHeader('Content-Disposition', `inline; filename="Offerte-${order.offer_number}.pdf"`);
    res.send(pdf);
  } catch (err) { next(err); }
});

router.get('/:id/invoice.pdf', async (req, res, next) => {
  try {
    const order = await loadOrderWithItems(req.params.id, req.user.id);
    if (!order) return res.status(404).json({ error: 'Beleg nicht gefunden.' });
    const pdf = await buildInvoicePdf(order, buildCustomer(req.user, order));
    res.setHeader('Content-Type', 'application/pdf');
    res.setHeader('Content-Disposition', `inline; filename="Rechnung-${order.invoice_number}.pdf"`);
    res.send(pdf);
  } catch (err) { next(err); }
});

module.exports = router;
