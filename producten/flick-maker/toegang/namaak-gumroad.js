// Een nagemaakte Gumroad voor de toets. De velden komen uit hun openbare documentatie (gumroad.com/api, licenses/verify)
// en uit hun openbare broncode (github.com/antiwork/gumroad, licenses_controller.rb). Alle gegevens zijn verzonnen.

const aankoop = (extra = {}) => ({
  seller_id: 'kL0psVL2admJSYRNs-OCMg==', product_id: '32-nPAicqbLj8B_WswVlMw==', product_name: 'namaak',
  permalink: 'QMGY', product_permalink: 'https://voorbeeld.gumroad.com/l/namaak', email: 'koper@example.com',
  price: 2900, gumroad_fee: 421, currency: 'usd', quantity: 1, discover_fee_charged: false, can_contact: true,
  referrer: 'direct', card: { visual: null, type: null }, order_number: 524459935, sale_id: 'FO8TXN==',
  sale_timestamp: '2027-01-18T10:00:00Z', variants: '', is_multiseat_license: false, ip_country: 'Netherlands',
  is_gift_receiver_purchase: false, refunded: false, disputed: false, dispute_won: false, id: 'FO8TXN==',
  created_at: '2027-01-18T10:00:00Z', custom_fields: [], chargebacked: false, ...extra,
});

export const json = (status, inhoud) => new Response(JSON.stringify(inhoud), { status, headers: { 'content-type': 'application/json' } });

export function maakGumroad() {
  /** @type {Map<string, object>} "product code" naar aankoop */
  const verkocht = new Map(), uitgezet = new Set();
  const g = {
    vragen: /** @type {any[]} */ ([]),
    /** Zet dit op een functie om een storing na te doen. */
    storing: /** @type {null | ((o: any) => any)} */ (null),
    verkoop: (product, code, extra) => verkocht.set(`${product} ${code}`, aankoop({ license_key: code, ...extra })),
    zetUit: (product, code) => uitgezet.add(`${product} ${code}`),
    async fetch(url, opties) {
      const q = Object.fromEntries(new URLSearchParams(String(opties.body)));
      g.vragen.push({ url, opties, q });
      if (g.storing) return g.storing(opties);
      const sleutel = `${q.product_id} ${q.license_key}`, p = verkocht.get(sleutel);
      if (!p) return json(404, { success: false, message: 'That license does not exist for the provided product.' });
      if (uitgezet.has(sleutel)) return json(404, { success: false, message: 'This license key has been disabled.' });
      return json(200, { success: true, uses: 0, purchase: p });
    },
  };
  return g;
}
